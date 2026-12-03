import sys


def read_input():
    return sys.stdin.read().strip()


def main():
    data = read_input()
    lines = data.splitlines()
    print(f"{len(lines)} lines")


if __name__ == "__main__":
    main()
