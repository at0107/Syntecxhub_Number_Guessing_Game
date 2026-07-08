import random
level = int(input("Choose difficulty: 1 (Easy: 1-50) or 2 (Hard: 1-100): "))
if level == 1:
    max_number = 50
else:
    max_number = 100
secret_number = random.randint(1,max_number)
attempts = 0
while True:
    guess = int(input(f"Please guess the number from 1 to {max_number}."))
    attempts += 1
    if guess < secret_number:
        print("Higher!")
    elif guess > secret_number:
        print("Lower!")
    else:
        print(f"Congratulations!You guess the number in {attempts} attempts!")
        break