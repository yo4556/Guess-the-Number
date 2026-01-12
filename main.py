import random

def random_numbers():
    number = random.randint(1, 100)
    compteur = 1
    print("Welcome !!!")
    print("Guess the number between 1 and 100")

    while True:
        guess = int(input(f"Attempt number {compteur} : "))

        if guess < number:
            print(f"The number is too low")
        else:
            print(f"The number is too high")

        if guess == number:
            print(f"Guessed in {compteur} try, see you next time !")
            break
        compteur += 1

random_numbers()