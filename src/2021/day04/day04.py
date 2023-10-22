import fileinput

lines = list(fileinput.input(files="input.txt"))
#lines = list(fileinput.input(files="test.txt"))
lines = list(map(lambda l: l.strip(), lines))

draw = list(map(lambda n : int(n), lines[0].split(",")))

lines = lines[2:]

boards = list()
for i in range(0, len(lines), 6) :
    board = list()
    for j in range(0, 5):
        l = list(map(lambda c : int(c), lines[i+j].split()))
        board.append(l)
    boards.append(board)

print(draw)
print(boards)


def play_number(n):
    for b in boards:
        for r in b:
            for i in range(0, 5):
                if r[i] == n:
                    r[i] = -1


def is_winning_board(b):
    for r in range(0, 5):
        if b[r][0] == -1 and b[r][1] == -1 and b[r][2] == -1  and b[r][3] == -1  and b[r][4] == -1:
            return True
    for c in range(0, 5):
        if b[0][c] == -1 and b[1][c] == -1 and b[2][c] == -1  and b[3][c] == -1  and b[4][c] == -1:
            return True
    return False


def score_of_board(b):
    sum =  0
    for r in range(0, 5):
        for c in range(0, 5):
            if b[r][c] != -1:
                sum += b[r][c]
    return sum


for n in draw:
    play_number(n)
    winner = False
    for b in boards:
        if is_winning_board(b):
            print(b)
            print(f"Answer: {score_of_board(b)*n}")
            winner = True
    # Remove winning boards
    boards = list(filter(lambda b : not is_winning_board(b), boards))



#print(lines)