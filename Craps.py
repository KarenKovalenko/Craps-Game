import random

WIN_NUMBERS = [7, 11]
LOSE_NUMBERS = [2, 3, 12]

def roll_dice():
    dice = [random.randint(1, 6), random.randint(1, 6)]
    total = sum(dice)
    print(f"You rolled {dice[0]} and {dice[1]} (Total: {total})")
    return total

def play_craps():
    print("Welcome to Craps Game!")

    first_roll = roll_dice()


    if first_roll in WIN_NUMBERS:
        print("You win on the first roll!")
        return

    if first_roll in LOSE_NUMBERS:
        print("Craps! You lose on the first roll.")
        return


    goal = first_roll
    print(f"Your goal number is {goal}")


    while True:
        roll = roll_dice()

        if roll == goal:
            print("You rolled the goal number! You win!")
            break
        elif roll == 7:
            print("You rolled 7 before the goal. You lose.")
            break


play_craps()
