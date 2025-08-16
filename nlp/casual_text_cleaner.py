import re

SLANG_MAP = {
    "gr8": "great",
    "btr": "better",
    "nyc": "nice",
    "lol": "laughing",
    "btw": "by the way",
    "plz": "please",
    "gud": "good"
}

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    words = text.split()
    cleaned = [SLANG_MAP.get(word, word) for word in words]
    return ' '.join(cleaned)
