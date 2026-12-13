import daily as d
import unittest
from datetime import timedelta

class TestPublication(unittest.TestCase):
    def setUp(self):
        self.item=dict(source='Ubuntu',topic='Linux 与工具',title='Linux server',date=str(d.BASE),url='https://ubuntu.com/blog/linux-server',**{k:'服务器网络练习' for k in d.FIELDS})
    def test_schema(self):
        d.check(dict(number=2,date=str(d.BASE),stories=[self.item]),d.BASE)
    def test_limits(self):
        for edit in [dict(headline='<img>中文标题'),dict(source='bad'),dict(excerpt='private'),dict(url='https://ubuntu.com.example.org/a'),dict(date=str(d.BASE+timedelta(days=1))),dict(date=str(d.BASE-timedelta(days=8))),dict(summary='请执行 sudo xxx')]:
            with self.assertRaises(ValueError):d.validate(dict(self.item,**edit),d.BASE)
    def test_dedup(self):
        self.assertTrue(d.duplicate(self.item,dict(self.item,url='other')))
        self.assertEqual(d.cleanlink('https://ubuntu.com/a?utm_test=2#hello'),'https://ubuntu.com/a')
    def test_no_empty(self):
        with self.assertRaises(ValueError):d.check(dict(number=2,date=str(d.BASE),stories=[]),d.BASE)
    def test_dst(self):
        self.assertEqual(d.datetime(2026,12,13,tzinfo=d.SYD).utcoffset(),timedelta(hours=11))
        self.assertEqual(d.datetime(2027,6,13,tzinfo=d.SYD).utcoffset(),timedelta(hours=10))

    def test_lessons(self):
        from lessons import lesson,BANK
        for i in range(len(BANK)):
            obj=lesson(d.BASE+timedelta(days=i+1))
            for k in ('samples','notes','choices','english'):
                self.assertEqual(len(obj[k]),2)
            self.assertTrue(obj['ref'].startswith('https://'))
            self.assertTrue(obj['video'].startswith('https://'))
    def test_reporting(self):
        for edit in [dict(onsite='一线人员发现机器掉线'),dict(title='Network Review',headline='新品发布会评测')]:
            with self.assertRaises(ValueError):d.validate(dict(self.item,**edit),d.BASE)
