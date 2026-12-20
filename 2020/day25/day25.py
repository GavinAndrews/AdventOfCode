#card_pk = 5764801
#door_pk = 17807724

card_pk, door_pk = map(int, open("input.txt").read().split())

def iteration(n2, sn):
    #Set the value to itself multiplied by the subject number.
    n2 = n2 * sn
    n2 = n2 % 20201227
    return n2


found_subject_number = -1

for subject_number in range(7,8):

    found_card = False
    found_door = False

    n = 1
    for loop_size in range(1,100000000):
        n = iteration(n, subject_number)
        if n == card_pk:
            card_loop = loop_size
            found_card = True
        if n == door_pk:
            door_loop = loop_size
            found_door = True

        if found_door and found_card:
            found_subject_number = subject_number
            break

    if found_door and found_card:
        break

print(f"Done {subject_number} {card_loop} {door_loop}")

n = 1
for loop_size in range(1,card_loop+1):
    n = iteration(n, door_pk)

print(n)

n = 1
for loop_size in range(1,door_loop+1):
    n = iteration(n, card_pk)

print(n)



