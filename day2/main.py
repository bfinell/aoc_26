import sys

def read_input():
    return sys.stdin.read().strip()

def main():
    data = read_input()
    lines = data.splitlines()
    print(f"{(lines)}")
    # game(lines)
    game2(lines)
    # game2("rybryb")

def game2(puzzle):
    _=[]

    for i in range(len(puzzle[0])):
        _.append(puzzle[0][i])
    _.sort()
    _="".join(_)
    r = _.count("r")
    o = _.count("o")
    y = _.count("y")
    g = _.count("g")
    b = _.count("b")
    v = _.count("v")
    print(r,o,y,g,b,v)
    print(r*6,o*6,y*6,g*6,b*6,v*6)
    print(1,1,1,2)
    print(r*6+o*6+y*6+g*6+b*6+v*6-5)



def game(lines):
    rules = {"r":1, 
            "o":2, 
            "y":3, 
            "g":4, 
            "b":5, 
            "v":6}
    print(rules)
    moves=lines[0]
    steps= rules[moves[0]]-rules["r"]
    print(moves,steps)
    for i in range(len(moves)-1):
        if rules[moves[i]] == rules[moves[i+1]]:
            steps += 6
        if rules[moves[i]] < rules[moves[i+1]]:
            steps += -(rules[moves[i]] - rules[moves[i+1]])
        if rules[moves[i]] > rules[moves[i+1]]:
            steps += (-(rules[moves[i]] - 6) + rules[moves[i+1]])
    print(steps)

if __name__ == "__main__":
    main()
