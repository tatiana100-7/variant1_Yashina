# main.py — точка входа в программу

import os
from student import Student

FILENAME = "students.txt"  # файл с данными студентов


# читает всех студентов из файла
def load_students():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r", encoding="utf-8") as f:
        return [Student.from_line(line) for line in f if line.strip()]


# выводит всех студентов
def show_all(students):
    for s in students:
        print(s)


# выводит студентов со средним баллом ниже 4.5 (основное задание)
def search_low_average(students):
    result = [s for s in students if s.average() < 4.5]
    if result:
        for s in result:
            print(s)
    else:
        print("Студентов со средним баллом ниже 4.5 нет.")


# добавляет нового студента с клавиатуры и сохраняет в файл
def add_student(students):
    s = Student()
    s.input_from_keyboard()
    s.save_to_file(FILENAME)
    students.append(s)
    print("Студент добавлен.")


def main():
    # если файла нет — создаём с тестовыми данными
    if not os.path.exists(FILENAME):
        test_data = [
            Student("Иванов И.И.", "ЗБ-11", [5, 5, 5, 5, 5]),
            Student("Петров П.П.", "ЗБ-11", [4, 3, 4, 3, 4]),
            Student("Сидорова С.С.", "ЗБ-12", [3, 3, 4, 3, 3]),
        ]
        for s in test_data:
            s.save_to_file(FILENAME)

    students = load_students()

    while True:
        print("\n1. Показать всех студентов")
        print("2. Студенты со средним баллом < 4.5")
        print("3. Добавить студента")
        print("0. Выход")

        choice = input("Выбор: ")

        if choice == "1":
            show_all(students)
        elif choice == "2":
            search_low_average(students)
        elif choice == "3":
            add_student(students)
        elif choice == "0":
            break


if __name__ == "__main__":
    main()