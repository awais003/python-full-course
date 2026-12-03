# NUMBER GUSSING GAME

secret_number = 7
guess = 0
attemps = 0

print("========NUMBER GUSSING GAME========")
print("Guess a number between 1 and 10!")

while guess != secret_number:
    guess = int(input("Enter your guess: "))
    attemps = attemps + 1

    if guess < secret_number:
        print("Too low! Try again")
    elif guess > secret_number:
        print("Too high! Try again")
    else:
        print("Congratulation! You guessed it")
        print(f"Total attempts: {attemps}")

print("=====GAME OVER======")