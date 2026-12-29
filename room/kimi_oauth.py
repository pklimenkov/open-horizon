"""One private Kimi client. MCP SDK handles authorization code, PKCE and client authentication."""
import hashlib
import html
import json
import os
from pathlib import Path
import re
import secrets
import sqlite3
import sys
import time
from contextlib import contextmanager
from urllib.parse import parse_qs, urlsplit

from mcp.server.auth.provider import (AuthorizationCode, RefreshToken, AuthorizeError,
    RegistrationError, TokenError, construct_redirect_uri)
from mcp.server.auth.routes import (build_metadata, create_auth_routes, create_protected_resource_routes, cors_middleware)
from mcp.server.auth.handlers.metadata import MetadataHandler
from mcp.server.auth.settings import ClientRegistrationOptions, RevocationOptions
from mcp.shared.auth import OAuthClientInformationFull, OAuthToken
from pydantic import AnyHttpUrl
from starlette.requests import Request
from starlette.responses import HTMLResponse, RedirectResponse, Response
from starlette.routing import Route, Router

BASE='/open-horizon/kimi'
PUBLIC='/.well-known/oauth-protected-resource/open-horizon/mcp'
META='/.well-known/oauth-authorization-server'+BASE
SCOPE='room'
ROOT=Path('/oauth')
def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()

class Kimi:
    def __init__(self,host,root=ROOT):
        self.host=host
        self.origin='https://'+host
        self.issuer=self.origin+BASE
        self.resource=self.origin+'/open-horizon/mcp'
        self.root=root
        options=ClientRegistrationOptions(enabled=True,valid_scopes=[SCOPE],default_scopes=[SCOPE])
        routes=create_auth_routes(self,AnyHttpUrl(self.issuer),client_registration_options=options)
        metadata=build_metadata(AnyHttpUrl(self.issuer),None,options,RevocationOptions())
        metadata.token_endpoint_auth_methods_supported=['client_secret_post','client_secret_basic','none']
        methods=['GET','OPTIONS']
        mapped=[Route(META,cors_middleware(MetadataHandler(metadata).handle,methods),methods=methods)]
        mapped.extend(Route(BASE+r.path,r.endpoint,methods=r.methods)
                      for r in routes if not r.path.startswith('/.well-known'))
        mapped.extend(create_protected_resource_routes(AnyHttpUrl(self.resource),
                      [AnyHttpUrl(self.issuer)],[SCOPE],'Open Horizon'))
        mapped.append(Route(BASE+'/consent',self.consent,methods=['GET','POST']))
        self.router=Router(routes=mapped,redirect_slashes=False)

    @contextmanager
    def db(self):
        con=sqlite3.connect(self.root/'sessions.db',timeout=2)
        try:
            with con:
                con.execute('CREATE TABLE IF NOT EXISTS records(kind TEXT, key TEXT, data TEXT, expiry INTEGER, PRIMARY KEY(kind,key))')
                con.execute('DELETE FROM records WHERE expiry<=?',(time.time(),))
                yield con
        finally:
            con.close()

    def put(self,db,kind,key,data,ttl):
        db.execute('INSERT OR REPLACE INTO records VALUES (?,?,?,?)',
                   (kind,digest(key),json.dumps(data),int(time.time())+ttl))

    def get(self,db,kind,key,consume=False):
        args=(kind,digest(key))
        row=db.execute('SELECT data FROM records WHERE kind=? AND key=?',args).fetchone()
        if row and consume:
            db.execute('DELETE FROM records WHERE kind=? AND key=?',args)
        return json.loads(row[0]) if row else None

    def callback(self):
        p=self.root/'callback'
        if not p.is_file():
            return ''
        uri=p.read_text().strip()
        if uri=='kimi-work-loopback':
            return uri
        parts=urlsplit(uri)
        if (parts.scheme!='https' or not re.fullmatch(r'[A-Za-z0-9.-]+',parts.netloc)
                or parts.fragment or not parts.path or parts.path=='/'):
            return ''
        return uri

    def allowed_callback(self,uri):
        setting=self.callback()
        if setting=='kimi-work-loopback':
            match=re.fullmatch(r'http://127\.0\.0\.1:([1-9][0-9]{0,4})/callback',uri)
            return bool(match and int(match[1])<=65535)
        return bool(setting and setting==uri)

    async def register_client(self,client):
        urls=client.redirect_uris or []
        if (len(urls)!=1 or urls[0].username or urls[0].password
                or urls[0].fragment or not self.allowed_callback(str(urls[0]))):
            raise RegistrationError('invalid_redirect_uri','Require the pinned Kimi callback')
        if client.token_endpoint_auth_method not in ('none','client_secret_basic','client_secret_post'):
            raise RegistrationError('invalid_client_metadata')
        with self.db() as db:
            if db.execute("SELECT COUNT(*) FROM records WHERE kind='client'").fetchone()[0]>=64:
                raise RegistrationError('invalid_client_metadata')
            self.put(db,'client',client.client_id,client.model_dump(mode='json'),900)

    async def get_client(self,client_id):
        with self.db() as db:
            v=self.get(db,'client',client_id)
        if v and self.allowed_callback(v['redirect_uris'][0]):
            return OAuthClientInformationFull.model_validate(v)

    async def authorize(self,client,params):
        if (params.resource not in (None,self.resource) or not params.state
                or not re.fullmatch('[A-Za-z0-9_-]{43}',params.code_challenge)
                or not self.allowed_callback(str(params.redirect_uri))
                or str(params.redirect_uri)!=str(client.redirect_uris[0]) or set(params.scopes or [])-{SCOPE}):
            raise AuthorizeError('invalid_request')
        ticket=secrets.token_urlsafe(32)
        with self.db() as db:
            if db.execute("SELECT COUNT(*) FROM records WHERE kind='request'").fetchone()[0]>=128:
                raise AuthorizeError('temporarily_unavailable')
            self.put(db,'request',ticket,dict(client_id=client.client_id,**params.model_dump(mode='json')),300)
        return self.issuer+'/consent?t='+ticket

    def pair(self):
        if not self.callback() or not (self.root/'guest').is_file():
            raise ValueError('Configure callback and guest first')
        pin=secrets.token_urlsafe(24)
        with self.db() as db:
            db.execute("DELETE FROM records WHERE kind='pin'")
            self.put(db,'pin',pin,True,300)
        return pin

    async def consent(self,request:Request):
        headers={'Cache-Control':'no-store','Referrer-Policy':'no-referrer',
                 'Content-Security-Policy':"default-src 'none'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'"}
        ticket=request.query_params.get('t','')
        if not re.fullmatch('[A-Za-z0-9_-]{43}',ticket):
            return Response(status_code=400)
        post=request.method=='POST'
        if post:
            if request.headers.get('origin')!=self.origin:
                return HTMLResponse('<p>Origin check failed. Reload the original consent page.</p>',status_code=403,headers=headers)
            pin=(await request.form()).get('pin','')
            if not isinstance(pin,str) or not re.fullmatch('[A-Za-z0-9_-]{32}',pin):
                return HTMLResponse('<p>Expected 32 characters.</p>',status_code=403,headers=headers)
        with self.db() as db:
            data=self.get(db,'request',ticket)
            if not data or not self.allowed_callback(data['redirect_uri']):
                return Response(status_code=400)
            if not post:
                target=urlsplit(data['redirect_uri'])
                dest=target.scheme+'://'+target.netloc
                headers['Content-Security-Policy']=f"default-src 'none'; form-action 'self' {dest}; frame-ancestors 'none'; base-uri 'none'"
                return HTMLResponse(f"""<meta charset=utf-8><meta name="referrer" content="same-origin"><title>Open Horizon · Kimi</title>
                <h1>Разрешить визиты Kimi?</h1><p>Клиент сможет читать общую комнату,
                писать и удалять свои реплики, менять берег и оставлять записки Павлу.</p>
                <p>Возврат в {html.escape(data['redirect_uri'])}</p>
                <p>Продолжайте только если сами начали подключение в Kimi.</p>
                <form method=post><label>Одноразовый код комнаты <input type=password name=pin
                autocomplete=off minlength=32 maxlength=32 required></label><button>Разрешить</button></form>""",headers=headers)
            client=self.get(db,'client',data['client_id'])
            if not client or not self.get(db,'pin',pin,True):
                return HTMLResponse('<p>Code unavailable or expired.</p>',status_code=403,headers=headers)
            self.get(db,'request',ticket,True)
            self.put(db,'client',data['client_id'],client,365*86400)
            code=secrets.token_urlsafe(32)
            state=data.pop('state')
            data.update(resource=self.resource,scopes=[SCOPE],expires_at=time.time()+90)
            self.put(db,'code',code,data,90)
        return RedirectResponse(construct_redirect_uri(data['redirect_uri'],code=code,state=state),303,
                                headers={'Cache-Control':'no-store','Referrer-Policy':'no-referrer'})

    async def load_authorization_code(self,client,code):
        with self.db() as db:
            data=self.get(db,'code',code)
        if data and data['client_id']==client.client_id:
            return AuthorizationCode(code=code,**data)

    async def load_refresh_token(self,client,refresh_token):
        with self.db() as db:
            data=self.get(db,'refresh',refresh_token)
        if data and data['client_id']==client.client_id:
            return RefreshToken(token=refresh_token,**data)

    def issue(self,client,kind,key):
        with self.db() as db:
            data=self.get(db,kind,key,True)
            if not data or data['client_id']!=client.client_id or data['resource']!=self.resource:
                raise TokenError('invalid_grant')
            access='ohk_'+secrets.token_urlsafe(32)
            refresh=secrets.token_urlsafe(48)
            info=dict(client_id=client.client_id,resource=self.resource,scopes=[SCOPE])
            self.put(db,'access',access,dict(info,callback=self.callback()),1800)
            self.put(db,'refresh',refresh,dict(info,expires_at=int(time.time())+2592000),2592000)
        return OAuthToken(access_token=access,expires_in=1800,refresh_token=refresh,scope=SCOPE)

    async def exchange_authorization_code(self,client,authorization_code):
        return self.issue(client,'code',authorization_code.code)

    async def exchange_refresh_token(self,client,refresh_token,scopes):
        return self.issue(client,'refresh',refresh_token.token)

    def guest(self,access):
        with self.db() as db:
            data=self.get(db,'access',access)
        if data and data['resource']==self.resource and data['callback']==self.callback():
            return (self.root/'guest').read_text().strip()

    async def __call__(self,scope,receive,send):
        request=Request(scope,receive)
        if request.headers.get('host')!=self.host:
            return await Response(status_code=400)(scope,receive,send)
        if request.url.path==BASE+'/token' and request.method=='POST':
            if request.headers.get('content-type','').split(';')[0].strip().lower()!='application/x-www-form-urlencoded':
                return await Response(status_code=415)(scope,receive,send)
            body=await request.body()
            resources=parse_qs(body.decode('utf8','replace'),keep_blank_values=True).get('resource',[])
            if resources and resources!=[self.resource]:
                return await Response(status_code=400)(scope,receive,send)
            async def replay():
                return {'type':'http.request','body':body,'more_body':False}
            receive=replay
        await self.router(scope,receive,send)

if __name__=='__main__':
    os.umask(0o077)
    provider=Kimi(os.environ.get('MCP_HOST','indigo-dev.com'))
    if sys.argv[1:]==['pair']:
        print(provider.pair())
    elif sys.argv[1:]==['revoke']:
        with provider.db() as db:
            db.execute('DELETE FROM records')
    else:
        sys.exit('pair | revoke')
