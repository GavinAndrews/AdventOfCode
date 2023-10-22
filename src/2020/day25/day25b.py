card_loop_size = 48945
door_loop_size = 59445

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

# done = False
# for subject_number in range(420, 421):
#     if done:
#         break
#     n = subject_number
#     for loop_size in range(0,10000000):
#         n = iteration(n)
#         if n == 14205034:
#             print(f"Solution: {n} {subject_number} {loop_size}")
#             done = True
#             break
# print("Done")

# Solution: 14205034 420 48945
# Solution: 18047856 420 59445


