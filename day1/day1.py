"""
the elves need you to finish decorating the north pole by december 12

The safe has a dial with only an arrow on it; around the dial are the numbers 0 through 99 in order. As you turn the dial, it makes a small click noise as it reaches each number.

the puzzle input contains a sequence of rotations, one per line.
rotation starts with L or R indicating direction
the it has a distance value with indicates how many clicks in that direction

the dial is a circle, so turning the dial left from 0 makes it go to 99
and turning it right from 99 makes it go to 0
(can represent this with modulo simply)

the dial begins at 50.

the password is the number of times the dial is left pointing at 0 after a rotation.

"""

# Step 1
# We'll read in the input and perform each operation, counting when it rests at 0.
def step1(filename):
    with open(filename) as file:
        lines = [line.rstrip() for line in file]
    
    password = 0
    dial = 50
    for line in lines:
        sign_op = 1
        if line[0] == "L":
            sign_op = -1
        click_op = int(line[1:])

        rotation_op = sign_op * click_op

        # use modulus to smoothe this over
        dial = (dial + rotation_op) % 100
        # print(dial)
        if dial == 0:
            password += 1    
    return password

print("= Step 1= ")
print(f"test answer: {step1('test_input.txt')}")
print(f"real answer: {step1('real_input.txt')}")

# Step 2
# We don't just want to count when it stops at 0, we want to count any time it is at 0, even moving through it.
# Also, note: a massive rotation like R1000 is allowed, and can make it point at 0 multiple times!
def step2(filename):
    with open(filename) as file:
        lines = [line.rstrip() for line in file]
    
    password = 0
    dial = 50
    for line in lines:
        sign_op = 1
        if line[0] == "L":
            sign_op = -1
        click_op = int(line[1:])

        full = click_op // 100
        partial = click_op % 100
        password += full

        delta = partial * sign_op
        next_dial = dial + delta

        if dial != 0:
            if sign_op == -1 and next_dial <= 0:
                password += 1
            elif sign_op == 1 and next_dial >= 100:
                password += 1

        dial = next_dial % 100
        
        # print(f"end of step, dial = {dial}")
    return password

print("\n= Step 2= ")
print(f"test answer: {step2('test_input.txt')}")
print(f"real answer: {step2('real_input.txt')}")  # smaller than 6580
# 6558