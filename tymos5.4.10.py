import re


class StringDict:
    def __init__(self, init_dict=None):
        self._data = {}
        self._pattern = re.compile(r'^[a-zA-Zа-яА-ЯёЁіІїЇєЄґҐ]+$')

        if init_dict:
            for key, val in init_dict.items():
                self[key] = val

    def _validate_key(self, key):
        if not isinstance(key, str) or not self._pattern.match(key):
            raise TypeError("Ключ повинен бути рядком, що містить лише літери укр/анг алфавіту.")

    def _validate_value(self, value):
        if not isinstance(value, list):
            raise TypeError("Значення повинно бути списком рядків.")
        for item in value:
            if not isinstance(item, str) or not self._pattern.match(item):
                raise TypeError("Елементи списку повинні бути рядками, що містять лише літери укр/анг алфавіту.")

    def __getitem__(self, key):
        self._validate_key(key)
        return self._data[key]

    def __setitem__(self, key, value):
        self._validate_key(key)
        self._validate_value(value)
        self._data[key] = list(value)

    def __len__(self):
        return len(self._data)

    def __contains__(self, key):
        if not isinstance(key, str) or not self._pattern.match(key):
            return False
        return key in self._data

    def __iadd__(self, other):
        if not isinstance(other, StringDict):
            raise TypeError("Правий операнд повинен бути екземпляром класу StringDict.")

        for key, val in other._data.items():
            if key in self._data:
                current_items = self._data[key]
                for item in val:
                    if item not in current_items:
                        current_items.append(item)
            else:
                self._data[key] = list(val)
        return self

    def __repr__(self):
        return repr(self._data)


if __name__ == "__main__":
    dict1 = StringDict()
    dict1["Кіт"] = ["Cat", "Мурзік"]
    dict1["Пес"] = ["Dog"]

    dict2 = StringDict()
    dict2["Кіт"] = ["Мурзік", "Кішка"]
    dict2["Пташка"] = ["Bird"]

    print("Словник 1:", dict1)
    print("Словник 2:", dict2)
    print("Довжина dict1:", len(dict1))
    print("Чи є 'Кіт' у dict1:", "Кіт" in dict1)

    dict1 += dict2
    print("Після += :", dict1)