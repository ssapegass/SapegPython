# utils.py

def translate(text, lang):
    translations = {
        "uk": {
            "enter_number": "Введіть ціле число n: ",
            "enter_lang": "Введіть мову інтерфейсу (uk або en): ",
            "saved": "Дані збережено у файл MyData.txt",
            "lang": "Мова: Українська",
            "number": "Ціле число n",
            "result": "Число {num} не є парним, закінчується цифрою 3",
            "even": "Число {num} є парним",
            "half": "{n}/2={half}"
        },
        "en": {
            "enter_number": "Enter integer n: ",
            "enter_lang": "Enter interface language (uk or en): ",
            "saved": "Data saved to file MyData.txt",
            "lang": "Language: English",
            "number": "Integer n",
            "result": "Number {num} is not even, ends with 3",
            "even": "Number {num} is even",
            "half": "{n}/2={half}"
        }
    }
    return translations.get(lang, translations["uk"]).get(text, text)


def check_number(n):
    half = n // 2
    is_even = half % 2 == 0
    ends_with_3 = str(half).endswith('3')
    return half, is_even, ends_with_3
