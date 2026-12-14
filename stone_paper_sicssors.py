import random

choices=["stone", "paper", "scissors"]
print("===Wellcome to the game of stone paper and scissors===")
print(":RULES:")
print("CHOOSE STONE,PAPER OR SCISSORS")
print("REMEMBER STONE BEATS SCISSORS \n SCISSORS BEATS PAPER \n AND PAPER BEATS STONE")
print("TO QUIT JUST ENTER QUIT")
while True:

    bot=random.choice(choices)


    you=str(input('Enter your choice: ')).lower()

    if you == bot:

        print(f"you picked {you} and bot chose {bot} its a draw!!")

    elif you == "stone":
        if bot == "paper":
            print(f"you lost you picked {you} bot picked {bot} ")
        else:
            print(f"you win you picked {you} bot picked {bot}")

    elif you == "paper":

        if bot == "stone":
            print(f"you lost you picked {you} bot picked {bot} ")
        else:
            print(f"you win you picked {you} bot picked {bot}")
    elif you == "scissors":


        if bot == "paper":
            print(f"you lost you picked {you} bot picked {bot} ")
        else:
            print(f"you win you picked {you} bot picked {bot}")
    elif you == "quit":
        break
    else:
        print("invalid choice")