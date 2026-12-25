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
