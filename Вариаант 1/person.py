# person.py — базовый класс

class Person:
    def __init__(self, full_name=""):
        self._full_name = full_name  # поле закрытое — инкапсуляция

    # свойство для чтения поля
    @property
    def full_name(self):
        return self._full_name

    # свойство для записи поля
    @full_name.setter
    def full_name(self, value):
        self._full_name = value

    def __str__(self):  # переопределяется в потомке — полиморфизм
        return f"Человек: {self._full_name}"
