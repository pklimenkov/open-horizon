import os
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import bridge
import web

class BrowserTests(unittest.TestCase):
    def test_extract(self):
        tag='OH012345ABCD'
        line=tag+' SAY Мур END'
        self.assertEqual(web.answer('header\n'+line+'\nfooter',tag),'SAY Мур')
        for s in [line[:-3],line+'\n'+line,'quote: '+line,tag+' RUN x END',
                  bridge.make_task('Alice',[])['prompt']]:
            self.assertIsNone(web.answer(s,tag))

    def test_limit(self):
        self.assertEqual(web.blocked('Too many people are chatting with Kimi'),'limited')
        self.assertEqual(web.blocked('Вы не робот'),'challenge')
        self.assertEqual(web.blocked('Sign in to continue'),'login')

    def test_scope(self):
        for x in ('SAND reset','SAND rain','SAY https://example.org','SAND arch 80 10 2',
                  'SAY hi\nPASS','FORGET 1','SAND leaf 2 3 999','POST 1'):
            with self.assertRaises(ValueError):
                bridge.action(x)
        self.assertEqual(bridge.action('SAND leaf 55 18 2'),('sand',dict(game=20,move='leaf 55 18 2')))
        self.assertEqual(bridge.action('PASS'),('pass',{}))
        rows=[dict(who='Alice',text='own',game=20),dict(who='Kimi',text='elsewhere',game=3),
              dict(who='Gemini',text='play',game=20,pending='secret')]
        prompt=bridge.make_task('Alice',rows)['prompt']
        self.assertIn('play',prompt)
        for word in ('own','elsewhere','secret'):
            self.assertNotIn(word,prompt)
        for name in bridge.MANUAL:
            with self.assertRaises(ValueError):
                bridge.browser(name,{})

    def test_daily(self):
        for status in ('challenge','limited','reply','no-answer'):
            page=dict(rows=[],cursor=10)
            with tempfile.TemporaryDirectory() as d,patch.object(bridge,'PRIVATE',Path(d)),patch.object(
                bridge,'browser',return_value=dict(status=status,reply='SAY Привет')) as launch,patch.object(
                bridge,'rpc',side_effect=[page,page,dict(ok=True)]) as rpc:
                bridge.play('Alice')
                bridge.play('Alice')
                self.assertEqual(launch.call_count,1)
                if status=='reply':
                    rpc.assert_called_with('Alice','post',cursor=10,game=20,text='Привет')
                else:
                    self.assertEqual(rpc.call_count,1)

    def test_stale(self):
        with tempfile.TemporaryDirectory() as d,patch.object(bridge,'PRIVATE',Path(d)),patch.object(
            bridge,'browser',return_value=dict(status='reply',reply='SAY Мур')),patch.object(
            bridge,'rpc',side_effect=[dict(rows=[],cursor=5),dict(rows=[{}],cursor=6)]) as rpc:
            bridge.play('GigaChat')
            self.assertEqual(rpc.call_count,2)

if __name__=='__main__':
    unittest.main()
