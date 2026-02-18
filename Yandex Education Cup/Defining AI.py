'''
Скриптон так долго работал с нейросетями, что, как ему кажется, научился их понимать лучше них самих.
У него появилась гипотеза, что по сгенерированному сетью тексту можно определить, на каком именно стиле текстов
нейросеть была обучена. Напишите программу, которая проверит эту гипотезу.

В файле "text.txt" записаны тексты через пустую строку, затем записана сгенерированная фраза.
Для каждого текста и проверочной фразы нужно составить словари слов, которые встречались за каждым из слов текста.
Значения словаря - слова с максимальной встречаемостью после слова-ключа. Слова проверяются без учёта регистра,
без знаков препинания, а слова с дефисом рассматриваются как два отдельных слова, апострофы в словах удаляются также,
как и знаки препинания.

Теперь самое важное - проверка гипотезы!
Взяв словарь текста и словарь фразы, найдём:
1. Для какого количества слов-ключей фразы есть ключ в словаре текста и
2. хотя бы одно значение по ключу фразы есть среди значений по этому ключу в словаре текста.
Если среди текстов найдётся фаворит, у которого это количество больше других, выведите номер этого текста и через
пробел - число соответствий. Если не найдено ни одного или одинаковое количество у нескольких текстов, выведите "0 0".
'''

import re
from collections import defaultdict


def preprocess_text(text):
    """Очищает текст согласно условиям:
    - Нижний регистр
    - Дефисы заменяются на пробелы
    - Апострофы удаляются
    - Знаки препинания удаляются
    """
    text = text.lower()
    text = text.replace("-", " ")
    text = text.replace("'", "")

    # Используем регулярку для очистки от не-букв/не-цифр/не-пробелов
    cleaned_text = re.sub(r'[^A-Za-zА-Яа-яЁё0-9\s]', '', text)

    return [w for w in cleaned_text.split() if w]


def build_ngram_dict(words):
    """Строит словарь: {key_word: {next_word: count}}"""
    ngram_dict = defaultdict(lambda: defaultdict(int))

    for i in range(len(words) - 1):
        current_word = words[i]
        next_word = words[i + 1]
        ngram_dict[current_word][next_word] += 1

    return ngram_dict


with open("text.txt", encoding="UTF-8") as f:
    content = f.read()

blocks = re.split(r'\n\s*\n', content.strip())  # Разделяем контент на блоки по пустым строкам

# Последние блок - это проверочная фраза
phrase_block = blocks[-1]
text_blocks = blocks[:-1]

# Обрабатываем проверочную фразу
phrase_words = preprocess_text(phrase_block)
phrase_dict = build_ngram_dict(phrase_words)

max_matches = -1
best_index = -1
ties = False

# Проходим по каждому тексту
for idx, text_block in enumerate(text_blocks):
    text_words = preprocess_text(text_block)
    text_dict = build_ngram_dict(text_words)

    current_matches = 0

    # Проверка гипотезы
    # Проходимся по ключам словаря фразы
    for key, phrase_next_words in phrase_dict.items():
        if key in text_dict:
            text_next_words = text_dict[key]

            # Проверяем, есть ли хотя бы одно общее слово-продолжение
            common_words = set(phrase_next_words.keys()) & set(text_next_words.keys())

            if len(common_words) > 0:
                current_matches += 1

    # Логика поиска фаворита
    if current_matches > max_matches:
        max_matches = current_matches
        best_index = idx + 1
        ties = False
    elif current_matches == max_matches and current_matches != -1:
        # Если количество совпадений такое же, как у текущего лидера, значит ничья
        ties = True

if max_matches <= 0 or ties:
    print("0 0")
else:
    print(f"{best_index} {max_matches}")
