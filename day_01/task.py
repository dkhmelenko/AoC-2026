def read_file(name):
    f = open(name, "r")
    return f.read()


def task1(data):
    counter = {}
    for d in data.split('\n'):
        counter[d] = counter.get(d, 0) + 1

    counter = dict(sorted(counter.items(), key=lambda item: item[1] * -1))

    result = list(counter.keys())
    result = int(result[0]) * int(result[1]) * int(result[2])

    return result


def task2(data):
    counter = {}
    for d in data.split('\n'):
        counter[d] = counter.get(d, 0) + 1

    counter = dict(sorted(counter.items(), key=lambda item: item[1] * 1))

    result = list(counter.keys())
    result = int(result[0]) * int(result[1]) * int(result[2])

    return result


data = read_file("day_01/input.txt")
# print(data)

print(task1(data))
print(task2(data))
