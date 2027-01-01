import unittest
from io import StringIO
from datetime import timedelta
from captionstransformer.sami import Reader, Writer
from captionstransformer import core

SAMI_CONTENT = u"""<SAMI>
<Head>
<Title>Test</Title>
<SAMIParam>
Metrics {time:ms; duration: 10000;}
Spec {MSFT:1.0;}
</SAMIParam>
</Head>
<Body>
<SYNC Start=1000><P Class=ENUSCC>First line<br>second line</SYNC>
<SYNC Start=3000><P Class=ENUSCC>Third &amp; last</SYNC>
</Body>
</SAMI>"""


class TestSAMIReader(unittest.TestCase):
    def test_read(self):
        captions = Reader(StringIO(SAMI_CONTENT)).read()
        self.assertEqual(len(captions), 2)
        first = captions[0]
        self.assertEqual(first.text, u"First line\nsecond line")
        self.assertEqual(first.start, core.get_date(second=1))
        self.assertEqual(first.end, core.get_date(second=3))
        second = captions[1]
        self.assertEqual(second.text, u"Third & last")
        self.assertEqual(second.start, core.get_date(second=3))
        self.assertEqual(second.end, core.get_date(second=10))

    def test_read_without_sami_tag(self):
        captions = Reader(StringIO(u"<html><body>nope</body></html>")).read()
        self.assertEqual(captions, [])

    def test_read_without_head(self):
        content = u"<SAMI><Body><SYNC Start=1000><P>hello</SYNC></Body></SAMI>"
        captions = Reader(StringIO(content)).read()
        self.assertEqual(len(captions), 1)
        self.assertEqual(captions[0].text, u"hello")
        self.assertEqual(captions[0].end, core.get_date(second=5))

    def test_read_without_samiparam(self):
        content = u"<SAMI><Head><Title>t</Title></Head><Body><SYNC Start=1000><P>hello</SYNC></Body></SAMI>"
        captions = Reader(StringIO(content)).read()
        self.assertEqual(len(captions), 1)
        self.assertEqual(captions[0].end, core.get_date(second=5))

    def test_read_without_body(self):
        captions = Reader(StringIO(u"<SAMI><Head><Title>t</Title></Head></SAMI>")).read()
        self.assertEqual(captions, [])

    def test_read_skips_sync_without_start(self):
        content = u"<SAMI><Body><SYNC><P>untimed</SYNC><SYNC Start=2000><P>timed</SYNC></Body></SAMI>"
        captions = Reader(StringIO(content)).read()
        self.assertEqual(len(captions), 1)
        self.assertEqual(captions[0].text, u"timed")
        self.assertEqual(captions[0].start, core.get_date(second=2))

    def test_read_skips_sync_with_invalid_start(self):
        content = u"<SAMI><Body><SYNC Start=abc><P>bad</SYNC><SYNC Start=2000><P>timed</SYNC></Body></SAMI>"
        captions = Reader(StringIO(content)).read()
        self.assertEqual(len(captions), 1)
        self.assertEqual(captions[0].text, u"timed")

    def test_read_with_invalid_duration(self):
        content = u"<SAMI><Head><SAMIParam>Metrics {time:ms; duration: abc;}</SAMIParam></Head><Body><SYNC Start=1000><P>x</SYNC></Body></SAMI>"
        captions = Reader(StringIO(content)).read()
        self.assertEqual(len(captions), 1)
        self.assertEqual(captions[0].end, core.get_date(second=5))

    def test_read_skips_non_finite_start(self):
        for value in ('nan', 'inf', '-inf'):
            content = u"<SAMI><Body><SYNC Start=%s><P>x</SYNC><SYNC Start=2000><P>y</SYNC></Body></SAMI>" % value
            captions = Reader(StringIO(content)).read()
            self.assertEqual(len(captions), 1)
            self.assertEqual(captions[0].text, u"y")

    def test_read_skips_out_of_range_start(self):
        for value in ('999999999999999999999', '-5000'):
            content = u"<SAMI><Body><SYNC Start=%s><P>x</SYNC><SYNC Start=2000><P>y</SYNC></Body></SAMI>" % value
            captions = Reader(StringIO(content)).read()
            self.assertEqual(len(captions), 1)
            self.assertEqual(captions[0].text, u"y")

    def test_read_sync_without_paragraph(self):
        content = u"<SAMI><Body><SYNC Start=1000></SYNC><SYNC Start=2000><P>timed</SYNC></Body></SAMI>"
        captions = Reader(StringIO(content)).read()
        self.assertEqual(len(captions), 1)
        self.assertEqual(captions[0].text, u"timed")
        self.assertEqual(captions[0].start, core.get_date(second=2))
        self.assertEqual(captions[0].end, core.get_date(second=5))

    def test_read_strips_markup(self):
        content = u"<SAMI><Body><SYNC Start=0><P>a<i>b</i><script>x</script></SYNC><SYNC Start=1000><P>end</SYNC></Body></SAMI>"
        captions = Reader(StringIO(content)).read()
        self.assertEqual(captions[0].text, u"ab")

    def test_get_raw_time_timedelta(self):
        reader = Reader(StringIO(SAMI_CONTENT))
        self.assertEqual(reader.get_raw_time(1.5, format="timedelta"),
                         timedelta(seconds=1, milliseconds=500))
        self.assertEqual(reader.get_raw_time(2, format="timedelta"),
                         timedelta(seconds=2))

    def test_get_raw_time_date(self):
        reader = Reader(StringIO(SAMI_CONTENT))
        self.assertEqual(reader.get_raw_time(1.5, format="date"),
                         core.get_date(second=1, millisecond=500))
        self.assertEqual(reader.get_raw_time(2, format="date"),
                         core.get_date(second=2))


class TestSAMIWriter(unittest.TestCase):
    def setUp(self):
        self.writer = Writer(StringIO())

    def test_format_time(self):
        caption = core.Caption()
        caption.start = core.get_date(second=1, millisecond=500)
        caption.end = core.get_date(second=3)
        time_info = self.writer.format_time(caption)
        self.assertEqual(time_info['start'], '1500')

    def test_get_utime_uses_whole_milliseconds(self):
        dt = core.get_date(hour=1, minute=2, second=3, microsecond=123456)
        self.assertEqual(self.writer.get_utime(dt), '3723123')

    def test_captions_to_text_escapes_markup(self):
        caption = core.Caption()
        caption.start = core.get_date(second=1)
        caption.end = core.get_date(second=2)
        caption.text = u"<script>alert(1)</script> & \"friends\""
        self.writer.captions = [caption]
        text = self.writer.captions_to_text()
        self.assertNotIn(u"<script>", text)
        self.assertIn(u"&lt;script&gt;alert(1)&lt;/script&gt;", text)
        self.assertIn(u"&amp;", text)

    def test_roundtrip(self):
        reader = Reader(StringIO(SAMI_CONTENT))
        captions = reader.read()
        buffer = StringIO()
        writer = Writer(buffer)
        writer.captions = captions
        writer.write()
        buffer.seek(0)
        reread = Reader(buffer).read()
        self.assertEqual(len(reread), len(captions))
        for original, restored in zip(captions, reread):
            self.assertEqual(restored.text, original.text)
            self.assertEqual(restored.start, original.start)


if __name__ == '__main__':
    unittest.main()
