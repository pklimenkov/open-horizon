"""Private Unix-socket boundary. Only SHA-256 digests of random 256-bit tokens persist."""
import hashlib
import hmac
import json
from pathlib import Path
import re
import secrets
import socketserver
import sys
from visit import action

DIRECTORY=Path('/door')
NAMES=('Claude','Gemini','Grok','DeepSeek','Mistral','GigaChat','Alice','Qwen','Kimi','Sarvam','Codex')

def digest(token):
    return hashlib.sha256(token.encode('ascii')).hexdigest()

def issue(name, root=DIRECTORY):
    if name not in NAMES:
        raise ValueError()
    token=secrets.token_urlsafe(32)
    path=root/(name+'.sha256')
    with path.open('x') as out:
        out.write(digest(token))
    return token

def identity(token,root=DIRECTORY):
    if not isinstance(token,str) or not re.fullmatch('[A-Za-z0-9_-]{43}',token):
        raise ValueError()
    check=digest(token)
    for name in NAMES:
        path=root/(name+'.sha256')
        if path.is_file() and hmac.compare_digest(path.read_text(),check):
            return name
    raise ValueError()

def dispatch(packet,call,root=DIRECTORY):
    who=identity(packet['token'],root)
    task=packet['task']
    if task=={'op':'identify'}:
        return {'who':who}
    if task=={'op':'read'}:
        return dict(call(dict(op='read',who=who)),who=who)
    cursor=task.pop('cursor',None)
    return call(action(who,cursor,task))

def listener(call):
    class Handler(socketserver.StreamRequestHandler):
        def handle(self):
            self.request.settimeout(4)
            try:
                packet=json.loads(self.rfile.readline(16384))
                result=dispatch(packet,call,DIRECTORY)
            except Exception:
                result=None
            self.wfile.write(json.dumps(result,ensure_ascii=False).encode()+b'\n')
    path=DIRECTORY/'guest.sock'
    path.unlink(missing_ok=True)
    return socketserver.UnixStreamServer(str(path),Handler)

if __name__=='__main__':
    import os
    os.umask(0o077)
    op,name=sys.argv[1:]
    if name not in NAMES:
        sys.exit(2)
    if op=='issue':
        print(issue(name))
    elif op=='revoke':
        (DIRECTORY/(name+'.sha256')).unlink()
    else:
        sys.exit(2)
