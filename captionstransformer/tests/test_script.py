import unittest
from unittest import mock
from io import StringIO
import sys
from captionstransformer import script


class TestReadOptions(unittest.TestCase):

    def test_valid_options(self):
        test_args = ['script.py', '-i', 'input.srt', '-f', 'SRT', '-o', 'output.xml', '-g', 'transcript']
        with mock.patch.object(sys, 'argv', test_args):
            with mock.patch('os.path.exists', return_value=True):
                options = script.read_options()
        self.assertEqual(options['input'], 'input.srt')
        self.assertEqual(options['input_format'], 'SRT')
        self.assertEqual(options['output'], 'output.xml')
        self.assertEqual(options['output_format'], 'transcript')

    def test_missing_input_file(self):
        test_args = ['script.py', '-i', 'nonexistent.srt', '-f', 'SRT', '-o', 'output.xml', '-g', 'transcript']
        with mock.patch.object(sys, 'argv', test_args):
            with mock.patch('os.path.exists', return_value=False):
                result = script.read_options()
        self.assertIsNone(result)

    def test_invalid_input_format(self):
        test_args = ['script.py', '-i', 'input.srt', '-f', 'INVALID', '-o', 'output.xml', '-g', 'transcript']
        with mock.patch.object(sys, 'argv', test_args):
            with mock.patch('os.path.exists', return_value=True):
                result = script.read_options()
        self.assertIsNone(result)

    def test_invalid_output_format(self):
        test_args = ['script.py', '-i', 'input.srt', '-f', 'SRT', '-o', 'output.xml', '-g', 'INVALID']
        with mock.patch.object(sys, 'argv', test_args):
            with mock.patch('os.path.exists', return_value=True):
                result = script.read_options()
        self.assertIsNone(result)

    def test_missing_required_options(self):
        test_args = ['script.py', '-i', 'input.srt', '-f', 'SRT']
        with mock.patch.object(sys, 'argv', test_args):
            with mock.patch('os.path.exists', return_value=True):
                result = script.read_options()
        self.assertIsNone(result)

    def test_invalid_option(self):
        test_args = ['script.py', '-x', 'invalid']
        with mock.patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit) as ctx:
                script.read_options()
            self.assertEqual(ctx.exception.code, 2)


class TestMain(unittest.TestCase):

    def test_main_with_none_options(self):
        with mock.patch.object(script, 'read_options', return_value=None):
            result = script.main()
        self.assertIsNone(result)

    def test_main_converts_file(self):
        srt_content = "1\n00:00:03,490 --> 00:00:07,430\nHello world\n"
        options = {
            'input': 'input.srt',
            'input_format': 'SRT',
            'output': 'output.sbv',
            'output_format': 'SBV',
        }
        with mock.patch.object(script, 'read_options', return_value=options):
            with mock.patch('builtins.open', mock.mock_open(read_data=srt_content)):
                script.main()


if __name__ == '__main__':
    unittest.main()
