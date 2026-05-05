# main.py — запуск задачи "Ящерица"
# Нужна библиотека: pip install Pillow
# Нужен файл island.png в этой же папке

from lizard import rotation

rotation('island.png', (200, 550, 250), '#bed7fd')
print("Готово! Результат сохранён в lizard.png")