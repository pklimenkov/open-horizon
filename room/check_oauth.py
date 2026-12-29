"""Full loop with a disposable Kimi identity. Never touches the production key."""
import asyncio
import base64
import hashlib
from pathlib import Path
import secrets
import tempfile
from urllib.parse import parse_qs,urlsplit
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
import gateway
from kimi_oauth import Kimi, PUBLIC, META

async def run(root,method,desktop=False):
    oauth=gateway.oauth=Kimi(gateway.HOST,root)
    fake=secrets.token_urlsafe(32)
    async def exchange(token,task):
        if token==fake:
            return dict(who='Kimi')
    gateway.exchange=exchange
    cb='http://127.0.0.1:53123/callback' if desktop else 'https://client.example.org/oauth/callback'
    client=httpx.AsyncClient(base_url=oauth.origin,transport=httpx.ASGITransport(app=gateway.app))
    async with client as c:
        assert (await c.get(PUBLIC)).json()['authorization_servers']==[oauth.issuer]
        meta=(await c.get(META)).json()
        assert meta['issuer']==oauth.issuer
        reg=meta['registration_endpoint']
        body=dict(redirect_uris=[cb],grant_types=['authorization_code','refresh_token'],
                  token_endpoint_auth_method=method,scope='room')
        assert (await c.post(reg,json=body)).status_code==400
        (root/'callback').write_text('kimi-work-loopback' if desktop else cb)
        if desktop:
            for bad in ['http://localhost:53123/callback','http://127.0.0.2:53123/callback',
                        cb+'?next=x',cb+'/other','http://127.0.0.1:0/callback','https://example.org/callback']:
                assert not oauth.allowed_callback(bad)
                assert (await c.post(reg,json=dict(body,redirect_uris=[bad]))).status_code==400
        (root/'guest').write_text(fake)
        assert (await c.post(reg,json=dict(body,redirect_uris=[cb+'2']))).status_code==400
        r=await c.post(reg,json=body)
        assert r.status_code==201,r.text
        cid=r.json()['client_id']
        auth={}
        extra={}
        if method=='client_secret_basic':
            auth['auth']=(cid,r.json()['client_secret'])
        elif method=='client_secret_post':
            extra['client_secret']=r.json()['client_secret']
        verifier=secrets.token_urlsafe(48)
        challenge=base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip('=')
        params=dict(response_type='code',client_id=cid,state='random',scope='room',
                    redirect_uri=cb,resource=oauth.resource,code_challenge=challenge,code_challenge_method='S256')
        if desktop:
            changed=dict(params,redirect_uri=cb.replace('53123','53124'))
            assert (await c.get(meta['authorization_endpoint'],params=changed)).status_code==400
        r=await c.get(meta['authorization_endpoint'],params=params)
        page=r.headers['location']
        assert page.startswith(oauth.issuer+'/consent?'),page
        assert (await c.get(page)).status_code==200
        pin=oauth.pair()
        origin={'Origin':oauth.origin}
        assert (await c.post(page,data=dict(pin=pin))).status_code==403
        assert (await c.post(page,headers=origin,data=dict(pin='x'*32))).status_code==403
        r=await c.post(page,headers=origin,data=dict(pin=pin))
        assert r.status_code==303
        assert (await c.post(page,headers=origin,data=dict(pin=pin))).status_code==400
        parsed=parse_qs(urlsplit(r.headers['location']).query)
        assert parsed['state']==['random']
        token=meta['token_endpoint']
        grant=dict(grant_type='authorization_code',code=parsed['code'][0],client_id=cid,
                   redirect_uri=cb,resource=oauth.resource,code_verifier=verifier)
        if method!='none':
            assert (await c.post(token,data=grant)).status_code in (400,401)
        grant.update(extra)
        assert (await c.post(token,data=dict(grant,resource=cb),**auth)).status_code==400
        assert (await c.post(token,data=dict(grant,code_verifier='A'*64),**auth)).status_code==400
        r=await c.post(token,data=grant,**auth)
        assert r.status_code==200,r.text
        pair=r.json()
        assert (await c.post(token,data=grant,**auth)).status_code==400
        refresh=dict(grant_type='refresh_token',client_id=cid,refresh_token=pair['refresh_token'],**extra)
        r=await c.post(token,data=refresh,**auth)
        assert r.status_code==200,r.text
        assert (await c.post(token,data=refresh,**auth)).status_code==400
        c.headers['Authorization']='Bearer '+r.json()['access_token']
        async with streamable_http_client(oauth.resource,http_client=c) as (read,write,_):
            async with ClientSession(read,write) as session:
                await session.initialize()
                answer=await session.call_tool('enter_room',{})
                assert not answer.isError and 'Kimi' in answer.content[0].text
        with oauth.db() as db:
            db.execute('DELETE FROM records')
        assert (await c.post(oauth.resource)).status_code==401
        print(method,'OAuth OK: discovery, consent, S256, rotation, Kimi MCP, revocation')

async def main():
    async with gateway.lifespan(None):
        for method in ('none','client_secret_post','client_secret_basic'):
            for desktop in (False,True):
                with tempfile.TemporaryDirectory() as tmp:
                    await run(Path(tmp),method,desktop)

if __name__=='__main__':
    asyncio.run(main())
