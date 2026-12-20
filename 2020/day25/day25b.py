# The handshake: both public keys are 7 transformed some secret number of times (the loop size).
# Find each loop size by transforming 7 until the public key comes up, then transform the other
# device's public key that many times; both ways give the same encryption key.

subject_number = 7
card_pk, door_pk = map(int, open("input.txt").read().split())

# subject_number = 7
# card_loop_size = 8
# door_loop_size = 11

n = 1

def iteration(n2, sn):
    #Set the value to itself multiplied by the subject number.
    n2 = n2 * sn
    n2 = n2 % 20201227
    return n2



#Set the value to the remainder after dividing the value by 20201227.
#The card always uses a specific, secret loop size when it transforms a subject number. The door always uses a different, secret loop size.


#5764801

def find_loop_size(public_key):
    n = 1
    loop_size = 0
    while n != public_key:
        n = iteration(n, subject_number)
        loop_size += 1
    return loop_size


card_loop_size = find_loop_size(card_pk)
door_loop_size = find_loop_size(door_pk)
print(f"Loop sizes: card {card_loop_size}, door {door_loop_size}")

n = 1
for i in range(0, card_loop_size):
    n = iteration(n, subject_number)

card_public_key = n
print(f"Card Public Key: {card_public_key}")


n = 1
for i in range(0, door_loop_size):
    n = iteration(n, subject_number)

door_public_key = n
print(f"Door Public Key: {door_public_key}")

n = 1
for i in range(0, card_loop_size):
    n = iteration(n, door_public_key)

print(n)

n = 1
for i in range(0, door_loop_size):
    n = iteration(n, card_public_key)

print(n)
