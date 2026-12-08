import unittest
from pathlib import Path
from datetime import datetime, timedelta, timezone
from analyzer import report, analyze

class AnalyzerTests(unittest.TestCase):
    def test_sample(self):
        r = report(Path(__file__).parent/'sample.csv')
        self.assertEqual(r['events_processed'],14)
        self.assertEqual(len(r['invalid_rows']),1)
        self.assertEqual({a['rule'] for a in r['alerts']},{'repeated_failures','success_after_failures','possible_password_spray'})
        self.assertEqual(r['alert_count'],3)
    def test_old_failures_expire(self):
        t = datetime(2026,1,1,tzinfo=timezone.utc)
        events = [(t+timedelta(minutes=11*i),'a','192.0.2.1','failure') for i in range(6)]
        self.assertEqual(analyze(events),[])
    def test_unsorted_and_threshold(self):
        t = datetime(2026,1,1,tzinfo=timezone.utc)
        events = [(t+timedelta(minutes=i),'a','192.0.2.1','failure') for i in range(3)]
        self.assertEqual(len(analyze(events[::-1],3)),1)
    def test_distinct_users(self):
        t = datetime(2026,1,1,tzinfo=timezone.utc)
        events = [(t,'a','192.0.2.1','failure') for _ in range(5)]
        self.assertNotIn('possible_password_spray',[a['rule'] for a in analyze(events)])
    def test_invalid_config(self):
        with self.assertRaises(ValueError): analyze([],1)
