"""
cmi_calculator.py
Dictionary-based (v1) Code-Mixing Index for Hindi-English text.
Same logic as index.html: CMI = 100 * (1 - max(language_count) / total_words)
"""
import re
import sys

HINDI_WORDS = {
    "hai", "hain", "ho", "hoon", "tha", "thi",
    "tu", "tum", "tera", "teri", "mera", "meri", "mere",
    "mujhe", "tujhe", "usse", "unse", "humein", "tumhe",
    "kya", "kaisa", "kesa", "kaise", "kesi", "kyun", "kyu", "kahan",
    "nahi", "nahin", "na", "haan", "han",
    "aana", "aaya", "aya", "jaana", "jana",
    "milna", "milne", "dekhna", "karna", "karo", "kar",
    "bhai", "bahan", "yaar", "dost", "saale", "sale", "saala",
    "ke", "ka", "ki", "ko", "se", "mein", "pe", "par",
    "abhi", "kal", "aaj", "phir", "bhi", "toh", "to",
    "acha", "accha", "theek", "thik", "bas",
}

DEVANAGARI = re.compile(r"[\u0900-\u097F]")
TOKEN = re.compile(r"[A-Za-z\u0900-\u097F]+")


def normalize(word: str) -> str:
    """Lowercase + repeated letters collapse (tuuu -> tu)."""
    return re.sub(r"(.)\1+", r"\1", word.lower())


NORMALIZED_HINDI = {normalize(w) for w in HINDI_WORDS}


def lang_of(word: str) -> str:
    if DEVANAGARI.search(word):
        return "hi"
    if word.lower() in HINDI_WORDS or normalize(word) in NORMALIZED_HINDI:
        return "hi"
    return "en"


def compute_cmi(text: str) -> dict:
    words = TOKEN.findall(text)
    tags = [lang_of(w) for w in words]
    hi, en = tags.count("hi"), tags.count("en")
    total = len(words)
    cmi = 0.0 if total == 0 else round(100 * (1 - max(hi, en) / total), 1)
    return {"cmi": cmi, "hindi": hi, "english": en, "total": total}


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or input("Text: ")
    r = compute_cmi(text)
    print(f"CMI Score: {r['cmi']} | Hindi words: {r['hindi']} | "
          f"English words: {r['english']} | Total: {r['total']}")
