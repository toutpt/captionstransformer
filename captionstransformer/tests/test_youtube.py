import unittest
from unittest import mock
from io import BytesIO
from captionstransformer import youtube, core


class TestYoutube(unittest.TestCase):

    def test_get_video_id(self):
        classic = youtube.get_video_id("http://www.youtube.com/watch?v=KETCcNzrOb4")
        self.assertEqual(classic, 'KETCcNzrOb4')

        https = youtube.get_video_id("https://www.youtube.com/watch?v=KETCcNzrOb4")
        self.assertEqual(https, 'KETCcNzrOb4')

        notube = youtube.get_video_id("http://www.notube.com/watch?v=KETCcNzrOb4")
        self.assertEqual(notube, None)

        nov = youtube.get_video_id("http://www.youtube.com/watch?s=KETCcNzrOb4")
        self.assertEqual(nov, None)

        vnotfirst = youtube.get_video_id("http://www.youtube.com/watch?s=toto&v=KETCcNzrOb4")
        self.assertEqual(vnotfirst, "KETCcNzrOb4")

    def test_get_captions(self):
        xml = (u'<?xml version="1.0" encoding="utf-8" ?><transcript>'
               u'<text start="1.8" dur="3.16">Bonjour et bienvenue</text>'
               u'<text start="4.96" dur="4.6">Rock &amp; Roll</text>'
               u'</transcript>')
        url = "http://www.youtube.com/watch?v=KETCcNzrOb4"
        with mock.patch('captionstransformer.youtube.urlopen') as mock_urlopen:
            mock_urlopen.return_value = BytesIO(xml.encode('utf-8'))
            captions = youtube.get_captions(url, 'fr')

        mock_urlopen.assert_called_once_with(
            "http://video.google.com/timedtext?lang=fr&v=KETCcNzrOb4")
        self.assertEqual(len(captions), 2)
        self.assertEqual(captions[0].text, u"Bonjour et bienvenue")
        self.assertEqual(captions[0].start, core.get_date(second=1, millisecond=800))
        self.assertEqual(captions[1].text, u"Rock & Roll")


if __name__ == '__main__':
    unittest.main()