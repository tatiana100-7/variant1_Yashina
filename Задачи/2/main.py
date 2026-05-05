# main.py — запуск задачи "Форель"

from fish import angling

data = [
    'flat Flounder', 'sand Flounder fAsT',
    'pink Carp', 'mountain Carp',
    'Carp transpaRENT'
]
print(angling(*data))