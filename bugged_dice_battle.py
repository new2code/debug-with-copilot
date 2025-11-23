# Import the random module to easily generate pseudo-random numbers
import random

def dice_battle():
    die_1 = random.randint(1, 6)
    die_2 = random.randint(1, 6)

    if die_1 > die_2:
        return f"Player 1 rolled a {die_1} and Player 2 rolled a {die_2}. Player 1 wins!"
    elif die_1 < die_2:
        return f"Player 1 rolled a {die_1} and Player 2 rolled a {die_2}. Player 2 wins!"
    else:
        return f"Player 1 rolled a {die_1} and Player 2 rolled a {die_2}. It's a tie!"

print(dice_battle())
