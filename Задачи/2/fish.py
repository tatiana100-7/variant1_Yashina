# fish.py — логика задачи

def angling(*args):
    result = {}
    for line in args:
        words = line.split()
        fish = None
        traits = []
        for word in words:
            if word[0].isupper():
                fish = word.capitalize()
            else:
                traits.append(word.lower())
        if fish is None:
            continue
        if fish not in result:
            result[fish] = []
        result[fish].extend(traits)
    for fish in result:
        result[fish] = sorted(set(result[fish]), reverse=True)
    return result
