import sys


def read_input():
    return sys.stdin.read().strip()


def main():
    data = read_input()
    lines = data.splitlines()
    create_dict(lines)
    print(f"{len(lines)} lines")


def create_dict(lines):
    dict_of_values = {}
    for i in lines:
        if i not in dict_of_values:
            dict_of_values[i] = 1
        else:
            dict_of_values[i] = dict_of_values[i]+1
    print(dict_of_values)
    temp = find_biggest_value(dict_of_values)
    print(temp)
    dict_of_values.pop(temp[0])
    temp = find_biggest_value(dict_of_values)
    print(temp)
    dict_of_values.pop(temp[0])
    temp = find_biggest_value(dict_of_values)
    print(temp)


def find_biggest_value(_):
    values = []
    values = [k for k, v in _.items() if v == min(_.values())]
    print("-", values)
    return values


if __name__ == "__main__":
    main()
