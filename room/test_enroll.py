import unittest
from unittest.mock import patch
import enroll
import worker

class Enrollment(unittest.TestCase):
    @patch('enroll.subprocess.run')
    def test_all_guests(self,run):
        self.assertEqual(set(enroll.PROVIDERS),set(worker.SUPPORTED))
        self.assertEqual(set(enroll.DEFAULTS),set(worker.DEFAULT))
        secret='dummy'*8
        for name in enroll.PROVIDERS:
            model='gpt://folder/model/latest' if name in enroll.CUSTOM else ''
            enroll.install(name,secret,model)
            self.assertEqual(run.call_args.kwargs['input'],secret.encode())
            self.assertNotIn(secret,str(run.call_args.args))
            self.assertIn(name+'.free-only',run.call_args.args[0][-1])

    @patch('enroll.subprocess.run')
    def test_invalid_configuration(self,run):
        for name,model in [('Kimi',''),('Alice',"x'"),('Qwen','a\nb'),('Unknown','a'),('Gemini','x')]:
            with self.assertRaises(ValueError):
                enroll.install(name,'dummy'*8,model)
        run.assert_not_called()
