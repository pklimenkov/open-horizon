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
