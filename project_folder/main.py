# main.py

import os
from utils import translate, check_number

filename = "MyData.txt"

def read_data():
    if not os.path.exists(filename):
        return None
    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.read().splitlines()
            n = int(lines[0])
            lang = lines[1].strip().lower()
            return n, lang
    except Exception:
        return None


def save_data(n, lang):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"{n}\n{lang}")
    print(translate("saved", lang))


def main():
    data = read_data()
    if data is None:
        try:
            n = int(input(translate("enter_number", "uk")))
            lang = input(translate("enter_lang", "uk")).strip().lower()
            save_data(n, lang)
        except ValueError:
            print("Некоректне введення!")
        return

    n, lang = data
    if lang not in ("uk", "en"):
        lang = "uk"

    print(f"{translate('lang', lang)}")
    print(f"{translate('number', lang)}: {n}")

    if n < 0:
        n = abs(n)

    half, is_even, ends_with_3 = check_number(n)
    print(translate("half", lang).format(n=n, half=half))

    if is_even:
        print(translate("even", lang).format(num=half))
    elif ends_with_3:
        print(translate("result", lang).format(num=half))
    else:
        print(f"Число {half} не підходить під жодну умову.")


if __name__ == "__main__":
    main()
