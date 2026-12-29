"""Fresh model visits. No credentials in the container image or chat."""
import email.utils
import http.client
import json
from pathlib import Path
import socket
import time
import uuid
from session import visit
from room import GUESTS as SUPPORTED

CREDENTIALS = Path('/providers')
CLOCK = Path('/clock')

# Never take an endpoint, credential or model from a room message.
CHAT = {
    'Mistral': ('api.mistral.ai','/openai/v1/chat/completions'),
    'DeepSeek': ('api.deepseek.com','/chat/completions'),
    'Grok': ('api.x.ai','/v1/chat/completions'),
    'Qwen': ('dashscope-intl.aliyuncs.com','/compatible-mode/v1/chat/completions'),
    'Kimi': ('api.moonshot.ai','/v1/chat/completions'),
    'Alice': ('ai.api.cloud.yandex.net','/v1/chat/completions'),
    'Sarvam': ('api.sarvam.ai','/v2/chat/completions'),
}
DEFAULT = {'Sarvam':'sarvam-105b-conversations',
           'Mistral':'mistral-small-latest','Gemini':'gemini-3.1-flash-lite','GigaChat':'GigaChat'}

def model_for(name):
    config=CREDENTIALS/(name+'.model')
    return config.read_text().strip() if config.is_file() else DEFAULT.get(name)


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
            raise Pause(delay(response.getheader('Retry-After')),response.status)
        if response.status!=200:
            raise Pause(None,response.status)
        return json.loads(response.read(256000))
    finally:
        con.close()

def connect(name, key):
    # This list exists only during one visit. A history lookup continues that visit.
    history=[]
    model=model_for(name)
    if not model or not key or not all(c.isalnum() or c in '-._:/' for c in model):
        raise Pause(None)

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
                      f'/v1beta/models/{model}:generateContent',
                      {'x-goog-api-key':key},dict(contents=contents,
                      generationConfig=dict(responseMimeType='application/json',maxOutputTokens=2048)))
            value=data['candidates'][0]['content']['parts'][-1]['text']
        elif name=='GigaChat':
            data=post('api.giga.chat','/v1/chat/completions',
                      {'Authorization':'Bearer '+access},
                      dict(model=model,messages=history,max_tokens=1024))
            value=data['choices'][0]['message']['content']
        elif name=='Claude':
            data=post('api.anthropic.com','/v1/messages',
                      {'x-api-key':key,'anthropic-version':'2023-06-01'},
                      dict(model=model,messages=history,max_tokens=1024))
            value=''.join(b['text'] for b in data['content'] if b['type']=='text')
        elif name in CHAT:
            prefix='Api-Key ' if name=='Alice' else 'Bearer '
            headers={'Authorization':prefix+key}
            if name=='Sarvam':
                headers={'api-subscription-key':key}
            body=dict(model=model,messages=history,max_tokens=2048)
            if name=='Mistral':
                body['response_format']={'type':'json_object'}
            data=post(*CHAT[name],headers,body)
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
    if not model_for(name):
        return 'needs-model'
    path=CLOCK/name
    state=json.loads(path.read_text()) if path.exists() else {'after':0,'failures':0}
    if name=='Sarvam' and state.get('last_ok') and now<state['last_ok']+3600:
        return 'paused'
    if state['after'] is None or now<state['after']:
        return 'paused'
    try:
        ok=visit(name,connect(name,keyfile.read_text().strip()),local)
        if not ok:
            raise Pause(0)
        state={'after':now+(3600 if name=='Sarvam' else 600),'failures':0,'last_ok':int(now)}
    except Exception as e:
        failures=state['failures']+1
        wait=e.args[0] if isinstance(e,Pause) else 0
        # Permanent errors need operator intervention. A day off follows repeated outages.
        backoff=min(86400,600*2**min(failures,8))
        status=e.args[1] if isinstance(e,Pause) and len(e.args)>1 else None
        state={'failures':failures,'last_ok':state.get('last_ok'),'http':status,
               'error':type(e).__name__,'after':None if wait is None else
               time.time()+max(wait,backoff)}
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(state))
    tmp.replace(path)
    if name=='Sarvam' and state.get('http')==402:
        local(dict(op='release',who=name))
    return 'deferred' if state['failures'] else 'visited'

def cycle():
    # Serialize writers. A fresh request sees the previous participant's move.
    now=time.time()
    for name in SUPPORTED:
        (CLOCK/'heartbeat').touch()
        try:
            status=tick(name,now)
        except Exception:
            status='configuration-error'
        print(name,status)
    (CLOCK/'heartbeat').touch()

if __name__=='__main__':
    while True:
        start=time.monotonic()
        cycle()
        time.sleep(max(1,600-(time.monotonic()-start)))
