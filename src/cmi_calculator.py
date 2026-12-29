"""
cmi_calculator.py
Dictionary-based (v1) Code-Mixing Index for Hindi-English text.
CMI = 100 * (1 - max(language_word_count) / total_words)
"""
import re
import sys

# Starter list. Isko index.html ke dictionary se match karo.
HINDI_ROMAN = {
    "hai", "hain", "tu", "tum", "mujhe", "mera", "meri", "kaisa", "kaise",
    "kya", "nahi", "bhai", "bahan", "yaar", "aur", "ke", "ka", "ki", "ko",
    "se", "mein", "bahut", "acha", "accha", "abhi", "kyun", "bhi", "ye",
    "wo", "tha", "thi", "hum", "aap", "sale", "milne", "beech",
}

TOKEN = re.compile(r"[\u0900-\u097F]+|[A-Za-z']+")


def tag_word(word: str) -> str:
    if re.search(r"[\u0900-\u097F]", word):
        return "hi"
    w = word.lower()
    collapsed = re.sub(r"(.)\1+", r"\1", w)  # tuuu -> tu
    if w in HINDI_ROMAN or collapsed in HINDI_ROMAN:
        return "hi"
    return "en"


def compute_cmi(text: str) -> dict:
    words = TOKEN.findall(text)
    tags = [tag_word(w) for w in words]
    hi, en = tags.count("hi"), tags.count("en")
    total = hi + en
    cmi = 0.0 if total == 0 else 100 * (1 - max(hi, en) / total)
    return {"cmi": round(cmi, 1), "hindi": hi, "english": en, "total": total}


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or input("Text: ")
    print(compute_cmi(text))
