import fileinput


def to_real_name(s):
    match s:
        case 'A':
            return "Rock"
        case 'B':
            return "Paper"
        case other:
            return "Scissors"


def move_value(s):
    match s:
        case 'A':
            return 1
        case 'B':
            return 2
        case other:
            return 3


def game_outcome(player_1, player_2):
    if player_1 == player_2:
        return 0;
    match player_1:
        case 'A':  # Rock
            return 1 if player_2 == 'C' else -1
        case 'B':  # Paper
            return 1 if player_2 == 'A' else -1
        case other:  # Scissors
            return 1 if player_2 == 'B' else -1


lines = list(fileinput.input(files="input.txt"))


def part_1():
    mapping = {"X": "A", "Y": "B", "Z": "C"}
    total = 0
    for l in lines:
        s = l.strip().split(sep=" ")
        player_1 = s[0]
        player_2 = mapping[s[1]]
        game_value_to_player_2 = move_value(player_2) + 3 * (-game_outcome(player_1, player_2) + 1)
        print(
            f"{player_1} {to_real_name(player_1)} {s[1]} {to_real_name(player_2)} {game_outcome(player_1, player_2)} {game_value_to_player_2}")
        total = total + game_value_to_player_2
    print(total)
    return total

# part_1()

total = 0


def determine_move(opponent_move, required_outcome):
    match required_outcome:
        case 'Y':  # Draw
            return opponent_move
        case 'X':  # Lose
            match opponent_move:
                case 'A':  # Rock
                    return "C"  # Scissors
                case 'B':  # Paper
                    return "A"  # Rock
                case 'C':  # Scissors
                    return "B"  # Paper
        case 'Z':  # Win
            match opponent_move:
                case 'A':  # Rock
                    return "B"  # Paper
                case 'B':  # Paper
                    return "C"  # Scissors
                case 'C':  # Scissors
                    return "A"  # Rock


def part_2():
    global total
    for l in lines:
        s = l.strip().split(sep=" ")
        player_1 = s[0]
        player_2 = determine_move(s[0], s[1])
        game_value_to_player_2 = move_value(player_2) + 3 * (-game_outcome(player_1, player_2) + 1)
        print(
            f"{player_1} {to_real_name(player_1)} {s[1]} {to_real_name(player_2)} {game_outcome(player_1, player_2)} {game_value_to_player_2}")
        total = total + game_value_to_player_2
    print(total)
    return total


p_1 = part_1()
p_2 = part_2()

print(f"{p_1} {p_2}")
