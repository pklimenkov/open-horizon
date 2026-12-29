"""One-use loopback setup for a verified unbilled account. No access logs."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
import os
import re
import secrets
import subprocess
import sys
import time

HOST=os.environ.get('OH_ROOM_HOST','oh-room')
if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9.-]*',HOST):
    raise ValueError()

def install(name, key):
    if name not in ('Gemini','Mistral','GigaChat','Sarvam') or not re.fullmatch(r'[A-Za-z0-9._+/=-]{20,512}',key):
        raise ValueError()
    script=f"""set -eu
cd /opt/open-horizon-room
umask 077
test ! -e providers/{name}.key
tmp=$(mktemp providers/.new.XXXXXXXX)
trap 'rm -f "$tmp"' EXIT
cat > "$tmp"
chmod 400 "$tmp"
chown 65532:65532 "$tmp"
ln "$tmp" providers/{name}.key
install -m 400 -o 65532 -g 65532 /dev/null providers/{name}.free-only
"""
    subprocess.run(['ssh','-T','-oBatchMode=yes','-oStrictHostKeyChecking=yes',
                    '-oConnectTimeout=8',HOST,script],input=key.encode(),
                   stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True,timeout=22)

def serve(name):
    if name not in ('Gemini','Mistral','GigaChat','Sarvam'):
        raise ValueError()
    route='/'+secrets.token_urlsafe(24)
    class Setup(BaseHTTPRequestHandler):
        timeout=15
        def log_message(self,*args):
            pass
        def reply(self,status,html):
            self.send_response(status)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Cache-Control','no-store')
            self.send_header('Referrer-Policy','same-origin')
            self.send_header('Content-Security-Policy',"default-src 'none'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(html.encode())
        def valid(self):
            return self.path==route and self.headers.get('Host')==address
        def do_GET(self):
            if not self.valid():
                return self.reply(404,'')
            self.reply(200,f"""<title>Open Horizon · {name}</title><h1>{name} · {HOST}</h1>
            <p>Только для проекта без оплаты. Ключ будет установлен по SSH для регулярных визитов.</p>
            <form method="post" autocomplete="off"><label>Ключ {name}
            <input type="password" name="key" autocomplete="new-password" required minlength="20" maxlength="512"></label>
            <button>Установить на {HOST}</button></form>""")
        def do_POST(self):
            if not self.valid() or self.headers.get('Origin')!='http://'+address:
                return self.reply(403,'')
            try:
                size=int(self.headers['Content-Length'])
                if not 0<size<2048:
                    raise ValueError()
                key,=parse_qs(self.rfile.read(size).decode())['key']
                install(name,key.strip())
            except Exception:
                return self.reply(400,'Установка не выполнена')
            self.server.done=True
            self.reply(200,'Ключ установлен. Форма закрыта.')
    with HTTPServer(('127.0.0.1',0),Setup) as server:
        server.timeout=2
        server.done=False
        address='127.0.0.1:'+str(server.server_port)
        print('http://'+address+route,flush=True)
        end=time.monotonic()+300
        while not server.done and time.monotonic()<end:
            server.handle_request()

if __name__=='__main__':
    serve(sys.argv[1])
