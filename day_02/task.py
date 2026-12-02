def read_file(name):
    f = open(name, "r")
    return f.read()


def task1(data):
    counter = 0
    positions = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }
    current_pos = 0
    for d in data:
        if current_pos >= positions[d]:
            counter += 6 - current_pos + positions[d]
        else:
            counter += positions[d] - current_pos
        current_pos = positions[d]

    return counter


def task2(data):
    counter = 0
    positions = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }
    sort_order = {
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        "r": 6,
    }
    sorted_data = list(sorted(data, key=lambda item: sort_order[item] * -1))

    current_pos = 0
    for d in sorted_data:
        if current_pos >= positions[d]:
            counter += 6 - current_pos + positions[d]
        else:
            counter += positions[d] - current_pos
        current_pos = positions[d]

    return counter


data = read_file("day_02/input.txt")
# print(data)

print(task1(data))
print(task2(list(data)))
