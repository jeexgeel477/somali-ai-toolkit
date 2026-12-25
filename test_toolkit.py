import unittest
from somali_toolkit import normalize, tokenize, word_frequency, summary_prompt

class ToolkitTests(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize('  Af  Soomaali\n'), 'Af Soomaali')
    def test_tokenize(self):
        self.assertEqual(tokenize("Su'aal, jawaab! 123"), ["Su'aal", 'jawaab'])
    def test_frequency(self):
        self.assertEqual(word_frequency('Geel geel'), {'geel': 2})
    def test_prompt(self):
        self.assertTrue(summary_prompt('Tusaale').endswith('Tusaale'))

from somali_toolkit import clean_text, remove_stopwords, build_prompt, GLOSSARY
import subprocess
import sys

class ExtendedTests(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(clean_text('Af\x00  Soomaali\n'), 'Af Soomaali')
    def test_stopwords(self):
        self.assertEqual(remove_stopwords('Geel IYO faras'), ['Geel', 'faras'])
    def test_empty(self):
        self.assertEqual(tokenize('123 !'), [])
    def test_unicode(self):
        self.assertEqual(tokenize('Su’aal'), ['Su’aal'])
    def test_translate(self):
        self.assertTrue(build_prompt('translate', 'Hello').endswith('Hello'))
    def test_unknown(self):
        with self.assertRaises(ValueError):
            build_prompt('unknown', '')
    def test_glossary(self):
        self.assertEqual(GLOSSARY['data'], 'xog')
    def test_cli(self):
        result = subprocess.check_output([sys.executable, 'somali_toolkit.py', 'clean', 'Af  Soomaali'], text=True)
        self.assertEqual(result.strip(), 'Af Soomaali')
