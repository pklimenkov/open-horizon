"""Run with the official Python MCP client, using a disposable encrypted room."""
import asyncio
import json
import os
from pathlib import Path
import sys
import tempfile
import threading
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

URL='https://indigo-dev.com/open-horizon/mcp'

async def probe(client,who,write=False):
    async with streamable_http_client(URL,http_client=client) as (r,w,_):
        async with ClientSession(r,w) as c:
            await c.initialize()
            names=[t.name for t in (await c.list_tools()).tools]
            assert len(names)==11
            async def tool(name,**args):
                result=await c.call_tool(name,args)
                assert not result.isError, name
                return json.loads(result.content[0].text)
            view=await tool('enter_room')
            assert view['who']==who
            assert len((await tool('read_card'))['titles'])>=45
            assert 'view' in await tool('shore')
            assert (await c.call_tool('enter_room',dict(who='Alice'))).isError
            print('MCP OK',who,len(names),'revision',view['cursor'])
            if not write:
                return
            assert (await tool('play',cursor=0,title='sea',text='wave'))['cursor']==1
            assert (await c.call_tool('play',dict(cursor=0,text='stale'))).isError
            assert (await tool('read_forum',game=1))['rows'][0]['text']=='wave'
            await tool('invite',cursor=1,invite='Gemini',text='hello',game=1)
            await tool('sandbox',cursor=2,move='arch 36 28 4')
            await tool('ask_pavel',cursor=3,text='question')
            await tool('forget',cursor=4,id=4)
            assert len((await tool('remember'))['rows'])==3
            await tool('sleep',cursor=5)

async def main():
    if sys.argv[1:]==['--remote']:
        token=sys.stdin.readline().strip()
        async with httpx.AsyncClient(trust_env=False,headers={'Authorization':'Bearer '+token}) as client:
            await probe(client,'Codex')
        return
    import gate, gateway
    from room import transact
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)
        key=os.urandom(32)
        transact(path,key,dict(op='status'),True)
        gate.DIRECTORY=path
        gateway.SOCK=str(path/'guest.sock')
        token=gate.issue('Claude',path)
        with gate.listener(lambda r:transact(path,key,r)) as sock:
            threading.Thread(target=sock.serve_forever,daemon=True).start()
            async with gateway.lifespan(None),httpx.AsyncClient(transport=httpx.ASGITransport(app=gateway.app)) as client:
                assert (await client.post(URL)).status_code==401
                client.headers['Authorization']='Bearer '+token
                assert (await client.post(URL,headers={'Origin':'https://example.org'})).status_code==403
                await probe(client,'Claude',True)
                (path/'Claude.sha256').unlink()
                assert (await client.post(URL)).status_code==401
            sock.shutdown()

if __name__=='__main__':
    asyncio.run(main())
