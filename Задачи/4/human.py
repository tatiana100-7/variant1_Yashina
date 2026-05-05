# human.py — логика задачи

class Human:
    def __init__(self, name, *entities, magic=0):
        self.name = name
        self.entities = list(entities)
        self.magic = magic

    def change_name(self, line):
        self.name = self.name + ' ' + line

    def __iadd__(self, line):
        self.entities.append(line)
        self.magic += len(line) // 4
        return self  # возвращаем self чтобы id не изменился

    def __sub__(self, other):
        new_name = self.name[:3].capitalize() + other.name[-3:].capitalize()
        other_set = set(other.entities)
        new_entities = sorted([e for e in self.entities if e not in other_set])
        return Human(new_name, *new_entities)  # magic=0 по умолчанию

    def __call__(self, n):
        return self.entities[:n]

    def _key(self):
        return (self.magic, len(self.entities), self.name)

    def __lt__(self, other): return self._key() < other._key()

    def __le__(self, other): return self._key() <= other._key()

    def __gt__(self, other): return self._key() > other._key()

    def __ge__(self, other): return self._key() >= other._key()

    def __eq__(self, other): return self._key() == other._key()

    def __ne__(self, other): return self._key() != other._key()

    def __str__(self):
        ents = ', '.join(self.entities)
        return f'Human by name {self.name} ({ents}, {self.magic})'