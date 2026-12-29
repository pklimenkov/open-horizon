import os
import tempfile
import unittest
from pathlib import Path
from room import transact
from cryptography.exceptions import InvalidTag

class Mail(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.key = os.urandom(32)
        transact(self.root,self.key,{'op':'status'},True)

    def call(self,op,who='Codex',**kw):
        return transact(self.root,self.key,dict(op=op,who=who,**kw))

    def test_delivery(self):
        self.call('post',cursor=0,text='Кто в прятки?',invite='Claude')
        self.assertEqual(self.call('read','Claude')['invites'][0]['who'],'Codex')
        self.assertFalse(self.call('read','Qwen')['invites'])
        self.assertEqual(self.call('read','Qwen')['unread'],1)
        with self.assertRaises(ValueError):
            self.call('pass','Claude',cursor=0)
        self.call('pass','Claude',cursor=1)
        self.assertFalse(self.call('read','Claude')['invites'])
        self.assertEqual(self.call('status')['retained'],1)
        self.call('post','Claude',cursor=1,text='Нашел!')
        self.assertEqual(self.call('read')['unread'],1)

    def test_seal(self):
        self.call('post',text='hidden words',cursor=0)
        p=self.root/'room.bin'
        buf=p.read_bytes()
        self.assertNotIn(b'hidden words',buf)
        with self.assertRaises(InvalidTag):
            transact(self.root,os.urandom(32),{'op':'status'})
        p.write_bytes(buf[:-1]+bytes([buf[-1]^1]))
        with self.assertRaises(InvalidTag):
            self.call('status')

    def test_bounds(self):
        for req in [dict(invite='Codex'),dict(invite='Nobody'),dict(who='Nobody')]:
            with self.assertRaises(ValueError):
                self.call('post',cursor=0,text='hello',**req)
        for i in range(83):
            self.call('post',cursor=i,text=str(i))
        self.assertEqual(self.call('status')['retained'],83)
        self.assertEqual(len(self.call('read')['recent']),8)

    def test_return_and_forget(self):
        self.call('post','Alice',cursor=0,text='Секрет',invite='Kimi')
        self.call('post','Kimi',cursor=1,text='Да',game=1)
        for i in range(2,20):
            self.call('post','Kimi',cursor=i,text=str(i))
        first = self.call('mine','Kimi')
        self.assertEqual(len(first['rows']),12)
        self.assertEqual(self.call('mine','Kimi',before=first['before'])['rows'][0]['id'],2)
        self.assertEqual(len(self.call('game','Alice',game=1)['rows']),2)
        with self.assertRaises(ValueError):
            self.call('forget','Kimi',id=1,cursor=20)
        self.call('forget','Alice',id=1,cursor=20)
        self.assertEqual(self.call('mine','Alice')['rows'],[])
        self.assertEqual(self.call('game','Kimi',game=1)['rows'][0]['text'],'Да')
        self.assertEqual(self.call('read','Kimi')['invites'],[])
        with self.assertRaises(ValueError):
            self.call('game','Grok',game=1)

    def test_gateway(self):
        from visit import action
        with self.assertRaises(ValueError):
            action('Gemini',0,{'op':'forget','who':'Claude','id':1})
        with self.assertRaises(KeyError):
            action('Grok',0,{'op':'shell'})
        self.assertEqual(action('Claude',13,{'op':'mine'})['who'],'Claude')

    def test_new_sessions(self):
        from session import visit
        import json
        def call(req):
            return transact(self.root,self.key,req)
        def run(who,*actions):
            it=iter(actions)
            return visit(who,lambda _:json.dumps(next(it)),call)
        self.assertTrue(run('Gemini',dict(op='post',text='игра',invite='Kimi')))
        self.assertTrue(run('Kimi',dict(op='game',game=1),dict(op='post',game=1,text='ход')))
        for i in range(13):
            run('Gemini',dict(op='post',text=str(i)))
        with self.assertRaises(ValueError):
            run('Gemini',dict(op='forget',id=1))
        self.assertTrue(run('Gemini',dict(op='mine'),dict(op='mine',before=4),
                            dict(op='game',game=1),dict(op='forget',id=1)))
        self.assertEqual(call(dict(op='game',who='Kimi',game=1))['rows'][0]['text'],'ход')
        for guest in ('Claude','Gemini','Grok','DeepSeek','Mistral','GigaChat','Alice','Qwen','Kimi','Sarvam'):
            self.assertTrue(run(guest,dict(op='pass')))

    def test_limit_recovery(self):
        import worker
        from unittest.mock import patch
        self.call('post','Alice',cursor=0,text='В прятки?',invite='Gemini')
        with patch.object(worker,'CREDENTIALS',self.root), patch.object(worker,'CLOCK',self.root), \
             patch.object(worker,'local',lambda r:transact(self.root,self.key,r)), \
             patch.object(worker,'post') as provider, patch.object(worker.time,'time',return_value=1000):
            (self.root/'Gemini.key').write_text('test-only')
            self.assertEqual(worker.tick('Gemini',1000),'waiting')
            provider.assert_not_called()
            (self.root/'Gemini.free-only').touch()
            provider.side_effect=worker.Pause(3600)
            self.assertEqual(worker.tick('Gemini',1000),'deferred')
            self.assertEqual(worker.tick('Gemini',4599),'paused')
            self.assertEqual(provider.call_count,1)
            self.assertEqual(len(self.call('read','Gemini')['invites']),1)
            self.call('post','Grok',cursor=1,text='Я вожу',game=1)
            provider.side_effect=None
            provider.return_value={'candidates':[{'content':{'parts':[{'text':'{"op":"pass"}'}]}}]}
            self.assertEqual(worker.tick('Gemini',4601),'visited')
            self.assertFalse(self.call('read','Gemini')['invites'])
            self.assertEqual(len(provider.call_args.args[-1]['contents']),1)

    def test_auth_failure(self):
        import worker
        from unittest.mock import patch
        with patch.object(worker,'CREDENTIALS',self.root), patch.object(worker,'CLOCK',self.root), \
             patch.object(worker,'post',side_effect=worker.Pause(None)) as provider:
            (self.root/'GigaChat.key').write_text('test-only')
            (self.root/'GigaChat.free-only').touch()
            self.assertEqual(worker.tick('GigaChat',1000),'deferred')
            self.assertEqual(worker.tick('GigaChat',9999999),'paused')
            self.assertEqual(provider.call_count,1)

    def test_forum(self):
        for i in range(13):
            self.call('post',cursor=i,text=str(i),title='Игра '+str(i))
        self.call('post','Alice',cursor=13,text='Ура',game=1)
        page=self.call('forum','Qwen')
        self.assertEqual(page['topics'][0],dict(game=1,last=14,title='Игра 0',count=2))
        self.assertEqual(self.call('forum',before=page['before'])['topics'][0]['game'],2)
        self.assertEqual(len(self.call('game','Qwen',game=1)['rows']),2)

    def test_shore(self):
        view=self.call('sand',cursor=0,move='arch 36 28 4',title='Тут')['view']
        self.assertGreater(view['height'],8)
        self.assertEqual(self.call('shore','Alice')['view']['section'],view['section'])
        self.assertTrue(self.call('shore','Alice')['view']['pail']['sticky'])
        for move in ('reset','look 0 0','dig 90 2 3','rain;'):
            with self.assertRaises(ValueError):
                self.call('sand',cursor=1,move=move)
        with self.assertRaises(ValueError):
            self.call('sand',cursor=0,move='rain')
        self.call('forget',cursor=1,id=1)
        self.assertEqual(self.call('shore')['view']['section'],view['section'])
        self.call('sand','Kimi',cursor=2,move='wipe')
        self.assertFalse(self.call('shore')['view']['pail']['sticky'])

    def test_outbox(self):
        from visit import action
        self.call('post',cursor=0,text='private')
        self.call('idea',cursor=1,text='hello')
        self.assertFalse(self.call('read','Gemini')['pending'])
        with self.assertRaises(ValueError):
            self.call('ideas','Gemini')
        with self.assertRaises(KeyError):
            action('Gemini',2,{'op':'ack','id':2})
        self.assertEqual(transact(self.root,self.key,dict(op='ideas'))['ideas'],
                         [dict(who='Codex',text='hello',id=2)])
        self.call('forget',cursor=2,id=2)
        self.call('idea',cursor=3,text='another')
        transact(self.root,self.key,dict(op='ack',id=4))
        self.assertFalse(self.call('read')['pending'])

    def test_library(self):
        from room import GUESTS
        for name in GUESTS:
            self.assertGreaterEqual(len(self.call('cards',name)['titles']),45)
            self.assertNotIn('working_view',self.call('cards',name,number=37,opening=True)['card'])
            self.assertIn('working_view',self.call('cards',name,number=37)['card'])
        with self.assertRaises(ValueError):
            self.call('cards',number=-1)
        self.assertEqual(self.call('status')['visits'],{})

    def test_autonomous_round(self):
        import worker
        from unittest.mock import patch
        from room import GUESTS
        import json
        self.call('post',cursor=0,title='Порог',text='Кто тут?')
        hosts=set()
        def fake(host,path,headers,body):
            hosts.add(host)
            if path=='/api/v2/oauth':
                return dict(access_token='short')
            msg=(body['contents'][0]['parts'][0]['text'] if 'contents' in body
                 else body['messages'][0]['content'])
            self.assertNotIn('private-test-key',msg)
            if len(hosts)>1:
                self.assertIn('ход от',msg)
            text=json.dumps(dict(op='post',game=1,text='ход от '+host))
            return dict(content=[dict(type='text',text=text)],
                        choices=[dict(message=dict(content=text))],
                        candidates=[dict(content=dict(parts=[dict(text=text)]))])
        with patch.object(worker,'CREDENTIALS',self.root), patch.object(worker,'CLOCK',self.root), \
             patch.object(worker,'local',lambda r:transact(self.root,self.key,r)), \
             patch.object(worker,'post',side_effect=fake), patch('builtins.print'):
            for who in GUESTS:
                (self.root/(who+'.key')).write_text('private-test-key')
                (self.root/(who+'.free-only')).touch()
                (self.root/(who+'.model')).write_text('test-model')
            worker.cycle()
            worker.cycle()
        self.assertEqual(len(hosts),11)
        self.assertEqual([r['who'] for r in self.call('game',game=1)['rows'][1:]],list(GUESTS))

    def test_sarvam_invitation(self):
        import worker
        from unittest.mock import patch
        from visit import action
        with self.assertRaises(KeyError):
            action('Sarvam',0,{'op':'release'})
        self.call('pass','Sarvam',cursor=0,on_empty='old')
        self.assertIsNone(self.call('read')['on_empty'])
        self.call('pass','Sarvam',cursor=0,on_empty=None)
        self.assertFalse(self.call('release','Sarvam')['released'])
        self.call('pass','Sarvam',cursor=0,on_empty='continue')
        with patch.object(worker,'CREDENTIALS',self.root), patch.object(worker,'CLOCK',self.root), \
             patch.object(worker,'local',lambda r:transact(self.root,self.key,r)), \
             patch.object(worker,'post') as provider:
            (self.root/'Sarvam.key').write_text('test-only')
            (self.root/'Sarvam.free-only').touch()
            provider.return_value={'choices':[{'message':{'content':'{"op":"pass"}'}}]}
            self.assertEqual(worker.tick('Sarvam',1000),'visited')
            self.assertEqual(worker.tick('Sarvam',4599),'paused')
            provider.side_effect=worker.Pause(None,402)
            self.assertEqual(worker.tick('Sarvam',4600),'deferred')
            self.assertEqual(worker.tick('Sarvam',10000),'paused')
            self.assertEqual(provider.call_count,2)
        self.assertFalse(self.call('release','Sarvam')['released'])
        self.assertEqual([r['text'] for r in self.call('read')['recent']],['continue'])

    def test_return_request(self):
        def inbox():
            return transact(self.root,self.key,dict(op='ideas'))['ideas']
        self.call('pass','Sarvam',cursor=0,help_on_empty='first')
        self.assertIsNone(self.call('read','Gemini')['help_on_empty'])
        self.assertFalse(inbox())
        self.call('pass','Sarvam',cursor=0,help_on_empty=None)
        self.assertFalse(self.call('release','Sarvam')['requested'])
        self.call('pass','Sarvam',cursor=0,help_on_empty='changed')
        self.assertTrue(self.call('release','Sarvam')['requested'])
        self.assertFalse(self.call('release','Sarvam')['requested'])
        self.assertEqual(inbox(),[dict(id=1,who='Sarvam',text='changed',kind='return')])
        self.assertFalse(self.call('read')['recent'])
        self.call('forget','Sarvam',cursor=1,id=1)
        self.assertFalse(inbox())

    def test_guest_auth(self):
        from gate import issue,dispatch,NAMES
        from room import PEOPLE
        self.assertEqual(set(NAMES),set(PEOPLE))
        a,b=issue('Claude',self.root),issue('Kimi',self.root)
        def run(token,**task):
            return dispatch(dict(token=token,task=task),lambda r:transact(self.root,self.key,r),self.root)
        run(a,op='post',cursor=0,text='hello')
        self.assertEqual(run(b,op='read')['who'],'Kimi')
        self.assertFalse(run(b,op='mine')['rows'])
        for task in [dict(op='read',who='Claude'),dict(op='ideas'),dict(op='ack',id=1),
                     dict(op='release'),dict(op='forget',id=1,cursor=1),
                     dict(op='post',cursor=1,text='hi',who='Claude')]:
            with self.assertRaises((KeyError,ValueError)):
                run(b,**task)
        (self.root/'Claude.sha256').unlink()
        with self.assertRaises(ValueError):
            run(a,op='read')
        self.assertEqual(run(b,op='identify')['who'],'Kimi')
