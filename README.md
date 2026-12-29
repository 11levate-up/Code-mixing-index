# Code-Mixing Index (CMI) Calculator + Dataset Curator

A research-oriented toolkit for measuring code-mixing and curating Hindi-English code-switched language datasets.

## Problem
Low-resource code-switched languages (like Hindi-English / Hinglish) lack standardized 
tools to quantify how much a piece of text is "mixed." This makes it hard to build 
consistent datasets for training and evaluating multilingual NLP/speech models.

## Approach
This tool computes the Code-Mixing Index (CMI) of a given text/dataset, and helps curate 
and label Hindi-English code-switched samples for downstream research use.

## Features
- CMI score calculation for input text
- Dataset curation utilities for code-switched samples
- Live interactive website (GitHub Pages) with word-level Hindi/English highlighting
- Dictionary-based (v1) and IndicLID model-based (v2) language tagging

## How to Run
```bash
git clone https://github.com/11levate-up/Code-mixing-index.git
cd Code-mixing-index
python src/cmi_calculator.py "I love this film yaar"
```

Or just open the live website (GitHub Pages) and type your text.

## Results
## Results

Dictionary-based (v1), run with `python src/cmi_calculator.py`:

| Input | Hindi | English | Total | CMI |
|---|---|---|---|---|
| I love this film yaar | 1 | 4 | 5 | 20.0 |
| hi BROH KESA HAI TU SALE MUJHE MILNE NAHI AYA TUUU BHAI BAHAN KE BEECH I AM BROH OF YOURS | 12 | 8 | 20 | 40.0 |
| I finished the entire report today. | 0 | 0 | 6 | 0.0 |

Same results appear on the live website (checked manually).

### Example
Input: "hi BROH KESA HAI TU SALE MUJHE MILNE NAHI AYA TUUU BHAI BAHAN KE BEECH I AM BROH OF YOURS"

CMI Score: 68.4
Hindi words: 12 | English words: 5

### Dictionary-based approach (v1)
- Works well for common, pre-listed words (hai, tu, mujhe, bhai, bahan)
- Fails on unseen/slang words (e.g. "BROH", "DAALE" misclassified as English)
- Cannot generalize beyond its fixed word list

### Model-based approach (v2 — IndicLID)
Tested on isolated words:

| Word | Dictionary v1 | IndicLID v2 |
|------|---------------|-------------|
| mujhe | Hindi  | Hindi  |
| kaisa | Hindi  | Hindi  |
| hello | English  | English  |
| BROH | English ❌ (not real Hindi anyway) | Hindi (edge case) |

IndicLID generalizes to unseen words without needing a manually maintained 
list, at the cost of occasional confusion with closely related languages 
on short, context-free inputs (see Known Limitations).

## License
MIT


## Approach (Updated)
Word-level language detection now uses IndicLID (AI4Bharat) — a trained 
language identification model — instead of a fixed dictionary. This 
generalizes to unseen words, unlike a static word list.

## Known Limitations
- **Dictionary (v1):** words outside the fixed list are tagged English (e.g. `bohot`, `zyada`, `hoga`, `BROH`). It cannot generalize beyond its word list.
- **IndicLID (v2):** on isolated, context-free words the model can confuse Romanized Hindi with closely related languages (e.g. Maithili) and short English words with others (e.g. Telugu). Our wrapper treats any non-English prediction as Hindi, which is a simplification for the Hindi-English scope.
- **Scale:** with two languages the CMI formula gives a maximum of 50, while the website gauge shows 0-100.
