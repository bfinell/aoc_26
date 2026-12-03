import sys


def read_input():
    return sys.stdin.read().strip()


def main():
    data = read_input()
    lines = data.splitlines()
    print(f"{len(lines)} lines")
    part1(lines)


def part1(a):
    sum = 0
    for i in range(1, len(a)-2):
        for j in range(len(a)-2):
            for k in range(len(a)-2):
                try:
                    if i != 0 and i+j < len(a) and i+k < len(a) and a[j][k] == "#" and a[j][k+i] == "#" and a[j+i][k] == "#" and a[j+i][k+i] == "#":

                        sum += 1

                except Exception as e:
                    print(f"{e}:{k+i}--{k, i}--{len(a)}")
    print(sum)


# .....
# .....
# .##..
# .##..
# .....
if __name__ == "__main__":
    main()
