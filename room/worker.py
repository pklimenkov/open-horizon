"""Fresh model visits. No credentials in the container image or chat."""
import email.utils
import http.client
import json
from pathlib import Path
import socket
import time
import uuid
from session import visit

CREDENTIALS = Path('/providers')
CLOCK = Path('/clock')
SUPPORTED = ('Gemini','GigaChat')

class Pause(Exception):
    pass

def delay(value):
    if not value:
        return 0
    if value.isdigit():
        return int(value)
    try:
        return max(0,int(email.utils.parsedate_to_datetime(value).timestamp()-time.time())+1)
    except (TypeError,ValueError,OverflowError):
        return 0

def post(host, path, headers, body):
    con = http.client.HTTPSConnection(host,timeout=40)
    try:
        if isinstance(body,dict):
            headers['Content-Type']='application/json'
            body=json.dumps(body).encode()
        con.request('POST',path,body,headers)
        response=con.getresponse()
        if response.status in (408,429) or response.status>=500:
            raise Pause(delay(response.getheader('Retry-After')))
        if response.status!=200:
            raise Pause(None)
        return json.loads(response.read(256000))
    finally:
        con.close()

def connect(name, key):
    # This list exists only during one visit. A history lookup continues that visit.
    history=[]
    if name=='GigaChat':
        access=post('ngw.devices.sberbank.ru:9443','/api/v2/oauth',
                    {'RqUID':str(uuid.uuid4()), 'Authorization':'Basic '+key,
                     'Content-Type':'application/x-www-form-urlencoded','Accept':'application/json'},
                    b'scope=GIGACHAT_API_PERS')['access_token']
    def reply(message):
        history.append(dict(role='user',content=message))
        if name=='Gemini':
            contents=[dict(role='model' if r['role']=='assistant' else 'user',
                           parts=[dict(text=r['content'])]) for r in history]
            data=post('generativelanguage.googleapis.com',
                      '/v1beta/models/gemini-3.1-flash-lite:generateContent',
                      {'x-goog-api-key':key},dict(contents=contents,
                      generationConfig=dict(responseMimeType='application/json',maxOutputTokens=1024)))
            value=data['candidates'][0]['content']['parts'][-1]['text']
        elif name=='GigaChat':
            data=post('api.giga.chat','/v1/chat/completions',
                      {'Authorization':'Bearer '+access},
                      dict(model='GigaChat',messages=history,max_tokens=512))
            value=data['choices'][0]['message']['content']
        else:
            raise ValueError()
        history.append(dict(role='assistant',content=value))
        return value.strip().removeprefix('```json').removesuffix('```').strip()
    return reply

def local(req):
    with socket.socket(socket.AF_UNIX) as s:
        s.settimeout(8)
        s.connect('/bus/room.sock')
        s.sendall(json.dumps(req).encode()+b'\n')
        return json.loads(s.makefile('rb').readline(200000))

def tick(name, now):
    keyfile=CREDENTIALS/(name+'.key')
    if not keyfile.is_file() or not (CREDENTIALS/(name+'.free-only')).is_file():
        return 'waiting'
    path=CLOCK/name
    state=json.loads(path.read_text()) if path.exists() else {'after':0,'failures':0}
    if state['after'] is None or now<state['after']:
        return 'paused'
    try:
        ok=visit(name,connect(name,keyfile.read_text().strip()),local)
        if not ok:
            raise Pause(0)
        state={'after':now+600,'failures':0}
    except Exception as e:
        failures=state['failures']+1
        wait=e.args[0] if isinstance(e,Pause) else 0
        # Permanent errors need operator intervention. A day off follows repeated outages.
        backoff=min(86400,600*2**min(failures,8))
        state={'failures':failures,'after':None if wait is None else
               time.time()+max(wait,backoff)}
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(state))
    tmp.replace(path)
    return 'deferred' if state['failures'] else 'visited'

if __name__=='__main__':
    while True:
        start=time.monotonic()
        for name in SUPPORTED:
            try:
                status=tick(name,time.time())
            except Exception:
                status='configuration-error'
            print(name,status)
        (CLOCK/'heartbeat').touch()
        time.sleep(max(1,600-(time.monotonic()-start)))
