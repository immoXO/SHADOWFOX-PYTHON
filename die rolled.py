import random

num_rolls = 30     # how many times to roll the die (>=20)
rolls = []
six_count = 0
one_count = 0
double_six_count = 0
prev_roll = None

for i in range(num_rolls):
    r = random.randint(1, 6)   # roll a six-sided die (1 to 6)
    rolls.append(r)            # save the roll so we can print later

    if r == 6:
        six_count += 1         # count 6s
    if r == 1:
        one_count += 1         # count 1s

    # check if this roll and the previous roll are both 6
    if prev_roll == 6 and r == 6:
        double_six_count += 1

    prev_roll = r             # this roll for the next loop


print("Rolls:", rolls)
print("How many times you rolled a 6:", six_count)
print("How many times you rolled a 1:", one_count)
print("How many times you rolled two 6s in a row:", double_six_count)
