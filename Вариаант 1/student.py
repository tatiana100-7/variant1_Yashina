# student.py — класс студента, наследует Person

from person import Person


class Student(Person):  # наследование от Person
    def __init__(self, full_name="", group="", grades=None):
        super().__init__(full_name)  # вызов конструктора родителя
        self._group = group
        self._grades = grades if grades else [0] * 5  # 5 оценок по умолчанию

    @property
    def group(self):
        return self._group

    @group.setter
    def group(self, value):
        self._group = value

    @property
    def grades(self):
        return self._grades

    @grades.setter
    def grades(self, value):
        self._grades = value

    # считает средний балл по 5 предметам
    def average(self):
        return sum(self._grades) / 5

    # ввод данных студента с клавиатуры
    def input_from_keyboard(self):
        self.full_name = input("Фамилия и инициалы: ")
        self.group = input("Номер группы: ")
        subjects = ["Математика", "Физика", "Информатика", "История", "Английский"]
        self._grades = [int(input(f"Оценка по {s}: ")) for s in subjects]

    # дописывает студента в конец файла
    def save_to_file(self, filename):
        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"{self._full_name};{self._group};{','.join(map(str, self._grades))}\n")

    # создаёт объект из строки файла (формат: фио;группа;о1,о2,о3,о4,о5)
    @staticmethod
    def from_line(line):
        parts = line.strip().split(";")
        grades = list(map(int, parts[2].split(",")))
        return Student(parts[0], parts[1], grades)

    def __str__(self):  # полиморфизм — своя версия вывода
        return f"{self._full_name} | Группа: {self._group} | Ср. балл: {self.average():.2f}"