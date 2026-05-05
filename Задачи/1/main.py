# main.py — запуск задачи "Пещера колдуньи"

from cave import process_cave

lines = [
    'bundles of dried herbs on the walls',
    'a stuffed giant toad under the ceiling',
    'snakes in bird cages',
    'clouds of smoke from the fireplace',
    'snakes in bird cages',
]

for r in process_cave(lines):
    print(r)
