import unittest
import tempfile
from unittest.mock import patch

import brain as b


class Memory(unittest.TestCase):
    def setUp(self):
        self.rows = b.load()
        self.item = self.rows['erin']

    def test_links(self):
        b.links()

    def test_isolation(self):
        self.assertFalse(b.select(self.rows,'studio-joice-sousa'))

    def test_route(self):
        self.assertEqual(b.route('erro')[0],'systematic-debugging')
        for task in b.ROUTES:
            self.assertTrue(b.route(task))

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            b.validate([self.item,dict(self.item,id='novo')])

    def test_private(self):
        with self.assertRaises(ValueError):
            b.validate([dict(self.item,visibility='private')])

    def test_evidence(self):
        with self.assertRaises(ValueError):
            b.validate([dict(self.item,status='APROVADO',approved_by='Alex Santos',evidence=None)])

    def test_conflict_and_history(self):
        first = dict(self.item,status='APROVADO',approved_by='Alex Santos')
        last = dict(first,id='nova',version='2',created_at='2026-12-29',updated_at='2026-12-29')
        with self.assertRaises(ValueError):
            b.validate([first,last])
        rows = b.validate([dict(first,status='SUBSTITUIDO'),dict(last,supersedes='erin')])
        self.assertEqual(b.select(rows,'dark-academy',True)[0]['id'],'nova')
        self.assertIn('erin',rows)

    def test_idempotent(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(b,'M',b.Path(folder)):
            for _ in range(2):
                b.session('dark-school','produto','teste')
                b.index(b.load())
                b.catalog()
                b.links()
                current = {p:p.stat().st_mtime_ns for p in b.M.rglob('*.md')}
                if _:
                    self.assertEqual(previous,current)
                previous = current

    def test_missing_link(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(b,'M',b.Path(folder)):
            (b.M/'teste.md').write_text('[[ausente]]')
            with self.assertRaises(ValueError):
                b.links()
