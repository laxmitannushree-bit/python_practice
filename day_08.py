import random

jackpot = random.randint(1,100)
print(jackpot)
guess = int(input("chal  guess kar"))

counter = 1
while guess != jackpot:
    if guess < jackpot:
        print("guess higher")
    else:
        print("Guess lower")

    guess = int(input("Dobara guess kar"))
    counter += 1

print("Correct guess!")
print("you took", counter, "attempts.")



