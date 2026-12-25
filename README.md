# Somali AI Toolkit

An early-stage, dependency-free Python toolkit for Somali text preparation and AI prompt construction. It is intended for learners and developers working with Somali text.

## Quick start
Requires Python 3.9 or newer. Clone the repository and run Python from its root.

```python
from somali_toolkit import tokenize, word_frequency, summary_prompt
print(tokenize("Af-Soomaali waa luqad."))
print(word_frequency("Geel geel"))
print(summary_prompt("Tusaale"))
```

Run tests: `python -m unittest discover -v`

## Af-Soomaali
Qalabkani wuxuu fududeeyaa nadiifinta qoraalka, kala saarista ereyada, tirinta ereyada iyo diyaarinta prompt-ka soo koobista. Uma baahna API ama internet.

## Limitations
This is a starter release, not a trained NLP model. Tokenization is rule-based and does not perform morphological analysis. The prompt builder does not call an AI service. Adoption and impact have not yet been measured.

## Contributing
Report issues or propose improvements with Somali examples and tests. Do not submit private or unlicensed data.

License: MIT (see repository LICENSE).

## Version 0.2.0

New: control-character cleaning, a small editable stopword list, eight draft glossary entries, three prompt templates, and a command-line interface.

```sh
python somali_toolkit.py clean "Af  Soomaali"
python somali_toolkit.py tokenize "Geel iyo faras"
python somali_toolkit.py stopwords "Geel iyo faras"
python somali_toolkit.py glossary
python somali_toolkit.py prompt "Hello" --task translate
```

The glossary and stopwords are preliminary and invite native-speaker review. Removing stopwords may change meaning; do not use it for translation or faithful summarization. Prompts are text templates, not AI-generated results.
