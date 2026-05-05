# lizard.py — логика задачи

from PIL import Image


def rotation(filename, coords, bg_color):
    x, y, size = coords
    original = Image.open(filename)
    w, h = original.size

    # Вырезаем квадрат
    piece = original.crop((x, y, x + size, y + size))

    # Новое изображение того же размера с фоном
    new_img = Image.new('RGB', (w, h), bg_color)

    # 1) Левый верхний угол — без изменений
    new_img.paste(piece, (0, 0))

    # 2) По центру — поворот 90° по часовой стрелке
    piece_rotated = piece.transpose(Image.ROTATE_270)
    cx = (w - size) // 2
    cy = (h - size) // 2
    new_img.paste(piece_rotated, (cx, cy))

    # 3) Правый нижний угол — отражение по вертикальной оси
    piece_flipped = piece.transpose(Image.FLIP_LEFT_RIGHT)
    new_img.paste(piece_flipped, (w - size, h - size))

    new_img.save('lizard.png')