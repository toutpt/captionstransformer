import unittest
from captionstransformer.registry import REGISTRY
from captionstransformer import transcript, ttml, sbv, srt, sami


class TestRegistry(unittest.TestCase):

    def test_registry_has_all_formats(self):
        self.assertIn('transcript', REGISTRY)
        self.assertIn('TTML', REGISTRY)
        self.assertIn('SBV', REGISTRY)
        self.assertIn('SRT', REGISTRY)
        self.assertIn('SAMI', REGISTRY)

    def test_transcript_entry(self):
        entry = REGISTRY['transcript']
        self.assertEqual(entry['id'], 'transcript')
        self.assertIs(entry['reader'], transcript.Reader)
        self.assertIs(entry['writer'], transcript.Writer)
        self.assertEqual(entry['mimetype'], 'text/xml')
        self.assertEqual(entry['extension'], '.xml')

    def test_ttml_entry(self):
        entry = REGISTRY['TTML']
        self.assertEqual(entry['id'], 'TTML')
        self.assertIs(entry['reader'], ttml.Reader)
        self.assertIs(entry['writer'], ttml.Writer)
        self.assertEqual(entry['mimetype'], 'application/ttml+xml')
        self.assertEqual(entry['extension'], '.xml')

    def test_sbv_entry(self):
        entry = REGISTRY['SBV']
        self.assertEqual(entry['id'], 'SBV')
        self.assertIs(entry['reader'], sbv.Reader)
        self.assertIs(entry['writer'], sbv.Writer)
        self.assertEqual(entry['mimetype'], 'text/plain')
        self.assertEqual(entry['extension'], '.sbv')

    def test_srt_entry(self):
        entry = REGISTRY['SRT']
        self.assertEqual(entry['id'], 'SRT')
        self.assertIs(entry['reader'], srt.Reader)
        self.assertIs(entry['writer'], srt.Writer)
        self.assertEqual(entry['mimetype'], 'text/plain')
        self.assertEqual(entry['extension'], '.srt')

    def test_sami_entry(self):
        entry = REGISTRY['SAMI']
        self.assertEqual(entry['id'], 'SAMI')
        self.assertIs(entry['reader'], sami.Reader)
        self.assertIs(entry['writer'], sami.Writer)
        self.assertEqual(entry['mimetype'], 'text/plain')
        self.assertEqual(entry['extension'], '.smi')

    def test_each_entry_has_required_keys(self):
        required_keys = {'id', 'reader', 'writer', 'mimetype', 'extension'}
        for name, entry in REGISTRY.items():
            self.assertTrue(required_keys.issubset(entry.keys()),
                            f"{name} missing keys: {required_keys - set(entry.keys())}")


if __name__ == '__main__':
    unittest.main()
