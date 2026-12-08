import hashlib
import tempfile
import unittest
from pathlib import Path
from integrity import snapshot, compare


class TestIntegrity(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_hash(self):
        (self.root / 'a.txt').write_bytes(b'abc')
        self.assertEqual(snapshot(self.root)['a.txt'],
                         hashlib.sha256(b'abc').hexdigest())

    def test_modified(self):
        path = self.root / 'a.txt'
        path.write_bytes(b'old')
        before = snapshot(self.root)
        path.write_bytes(b'new')
        self.assertEqual(compare(before, snapshot(self.root))['modified'], ['a.txt'])

    def test_added_removed(self):
        (self.root / 'old.txt').touch()
        before = snapshot(self.root)
        (self.root / 'old.txt').unlink()
        (self.root / 'new.txt').touch()
        self.assertEqual(compare(before, snapshot(self.root)),
                         {'added': ['new.txt'], 'removed': ['old.txt'], 'modified': []})

    def test_unchanged(self):
        before = snapshot(self.root)
        self.assertFalse(any(compare(before, snapshot(self.root)).values()))

    def test_nested(self):
        (self.root / 'sub').mkdir()
        (self.root / 'sub' / 'a.txt').touch()
        self.assertIn('sub/a.txt', snapshot(self.root))

    def test_invalid_root(self):
        with self.assertRaises(ValueError):
            snapshot(self.root / 'missing')
