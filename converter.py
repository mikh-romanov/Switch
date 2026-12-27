from model import score

RU = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюяАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
EN = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'

eng_to_rus = {
    'q': "й", 'w': "ц", 'e': "у", 'r': "к", 't': "е", 'y': "н",
    'u': "г", 'i': "ш", 'o': "щ", 'p': "з", '[': "х", ']': "ъ",
    'a': "ф", 's': "ы", 'd': "в", 'f': "а", 'g': "п", 'h': "р",
    'j': "о", 'k': "л", 'l': "д", ';': "ж", "'": "э", '\\': "ё",
    'z': "я", 'x': "ч", 'c': "с", 'v': "м", 'b': "и", 'n': "т",
    'm': "ь", ',': "б", '.': "ю",


    'Q': "Й", 'W': "Ц", 'E': "У", 'R': "К", 'T': "Е", 'Y': "Н",
    'U': "Г", 'I': "Ш", 'O': "Щ", 'P': "З", '{': "Х", '}': "Ъ",
    'A': "Ф", 'S': "Ы", 'D': "В", 'F': "А", 'G': "П", 'H': "Р",
    'J': "О", 'K': "Л", 'L': "Д", ':': "Ж", '"': "Э", '|': "Ё",
    'Z': "Я", 'X': "Ч", 'C': "С", 'V': "М", 'B': "И", 'N': "Т",
    'M': "Ь", '<': "Б", '>': "Ю",

    '^': ",", '&': ".",
    '@': '"', '#': "№", '$': "%", '%': ":", '*': ";",
}

rus_to_eng = {
    'й': "q", 'ц': "w", 'у': "e", 'к': "r", 'е': "t", 'н': "y",
    'г': "u", 'ш': "i", 'щ': "o", 'з': "p", 'х': "[", 'ъ': "]",
    'ф': "a", 'ы': "s", 'в': "d", 'а': "f", 'п': "g", 'р': "h",
    'о': "j", 'л': "k", 'д': "l", 'ж': ";", 'э': "'", 'ё': "\\",
    'я': "z", 'ч': "x", 'с': "c", 'м': "v", 'и': "b", 'т': "n",
    'ь': "m", 'б': ",", 'ю': ".",

    'Й': "Q", 'Ц': "W", 'У': "E", 'К': "R", 'Е': "T", 'Н': "Y",
    'Г': "U", 'Ш': "I", 'Щ': "O", 'З': "P", 'Х': "{", 'Ъ': "}",
    'Ф': "A", 'Ы': "S", 'В': "D", 'А': "F", 'П': "G", 'Р': "H",
    'О': "J", 'Л': "K", 'Д': "L", 'Ж': ":", 'Э': '"', 'Ё': "|",
    'Я': "Z", 'Ч': "X", 'С': "C", 'М': "V", 'И': "B", 'Т': "N",
    'Ь': "M", 'Б': "<", 'Ю': ">",
}


def convert(text, direction):
    if direction is None:
        return 'Такого языка нет в доступности'

    if direction == 'no_symbols':
        return text
    ans = ''
    if direction == 'ru_to_en':
        for i in text:
            if i in rus_to_eng.keys():
                ans += rus_to_eng[i]
            else:
                ans += i
    elif direction == 'en_to_ru':
        for i in text:
            if i in eng_to_rus.keys():
                ans += eng_to_rus[i]
            else:
                ans += i
    else:
        raise ValueError()
    return ans


def detect_direction(text):
    eng = 0
    rus = 0
    for ch in text:
        if ch in EN:
            eng += 1
        elif ch in RU:
            rus += 1
        elif ch.isalpha():
            return None

    if rus == 0 and eng == 0: return 'no_symbols'
    if rus == 0: return 'en_to_ru'
    if eng == 0: return 'ru_to_en'
    
    words = text.split()
    ans = 0

    for word in words:
        ans += (score(convert(word, 'en_to_ru'), 'ru') - score(convert(word, 'ru_to_en'), 'en'))

    return 'en_to_ru' if ans > 0 else 'ru_to_en'
    