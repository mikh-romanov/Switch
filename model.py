import math
from collections import Counter

from wordfreq import top_n_list

RU = set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
EN = set("abcdefghijklmnopqrstuvwxyz")


def train(lang, alphabet):
    pairs = Counter()    
    firsts = Counter()
    for word in top_n_list(lang, 50000):
        if not set(word) <= alphabet:
            continue
        word = "^" + word + "$"
        for a, b in zip(word, word[1:]):
            pairs[a + b] += 1
            firsts[a] += 1
    return pairs, firsts, len(alphabet) + 1


MODELS = {"ru": train("ru", RU), "en": train("en", EN)}


def score(word, lang):
    
    pairs, firsts, size = MODELS[lang]
    word = "^" + word.lower() + "$"
    total = 0
    for a, b in zip(word, word[1:]):
        total += math.log((pairs[a + b] + 0.1) / (firsts[a] + 0.1 * size))
    return total

