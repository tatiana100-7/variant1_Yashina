# cave.py — логика задачи

def process_cave(lines):
    result = []
    for line in lines:
        new_line = []
        for i, ch in enumerate(line):
            if (i + 1) % 4 == 0:  # каждый 4-й символ удаляем
                pass
            else:
                new_line.append(ch)
        result.append(''.join(new_line))
    result.sort()
    return result