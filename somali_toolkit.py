"""Small dependency-free Somali text utilities."""
import re
import unicodedata
from collections import Counter


def normalize(text: str) -> str:
    """Normalize Unicode and whitespace without changing spelling."""
    return ' '.join(unicodedata.normalize('NFC', text).split())


def tokenize(text: str) -> list[str]:
    """Extract words, retaining internal apostrophes."""
    return re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)*", normalize(text), re.UNICODE)


def word_frequency(text: str) -> dict[str, int]:
    return dict(Counter(word.casefold() for word in tokenize(text)))


def summary_prompt(text: str) -> str:
    return 'Qoraalka soo socda si kooban ugu soo koob Af-Soomaali. Ha ku darin xog aan ku jirin qoraalka.\n\n' + text

# Small editable starter list, not a comprehensive linguistic resource.
STOPWORDS = frozenset('iyo ama oo ee waa ayaa baa ku ka la u in ay uu aan'.split())
GLOSSARY = {'artificial intelligence': 'garaadka macmalka ah', 'machine learning': 'barashada mashiinka', 'data': 'xog', 'model': 'moodel', 'token': 'qayb qoraal', 'prompt': 'tilmaan', 'training': 'tababar', 'evaluation': 'qiimayn'}
PROMPTS = {'summary': 'Qoraalka si kooban ugu soo koob Af-Soomaali. Ha ku darin xog cusub.', 'translate': 'Qoraalka u turjun Af-Soomaali. Ilaali macnaha.', 'explain': 'Qoraalka ku sharax Af-Soomaali fudud. Sheeg wixii aan caddayn.'}


def clean_text(text: str) -> str:
    """Remove control characters except whitespace; preserve punctuation."""
    return normalize(''.join(c for c in text if c.isspace() or unicodedata.category(c) != 'Cc'))


def remove_stopwords(text: str) -> list[str]:
    return [w for w in tokenize(text) if w.casefold() not in STOPWORDS]


def build_prompt(task: str, text: str) -> str:
    if task not in PROMPTS:
        raise ValueError(f'Unknown task: {task}')
    return PROMPTS[task] + '\n\n---\n' + text


def main() -> None:
    import argparse
    import json
    parser = argparse.ArgumentParser(description='Somali text utilities')
    parser.add_argument('command', choices=['clean', 'tokenize', 'frequency', 'stopwords', 'glossary', 'prompt'])
    parser.add_argument('text', nargs='?', default='')
    parser.add_argument('--task', choices=list(PROMPTS), default='summary')
    args = parser.parse_args()
    handlers = {'clean': clean_text, 'tokenize': tokenize, 'frequency': word_frequency, 'stopwords': remove_stopwords, 'glossary': lambda _: GLOSSARY, 'prompt': lambda text: build_prompt(args.task, text)}
    result = handlers[args.command](args.text)
    print(result if isinstance(result, str) else json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
