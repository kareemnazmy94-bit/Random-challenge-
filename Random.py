import random

print("Welcome to the random chanllege")
print("Level : ")
print("1-easy = 5 attempts")
print("2-meduim = 3 attempts")
print("3-hard = 2 attempts")
choice=input("Level (1,2,3) : ")
if choice == "1":
    attempts=5
elif choice =="2":
    attempts=3
elif choice =="3":
    attempts=2
else:
    print("You didn't choose the level correctly so you will start with default (3 attempts) ")
    attempts=3        

the_number = random.randint(1,31 )

while attempts > 0: 

    guess = input(f" Guess a number from 1 to 30 ! ({attempts} attempts left) ")
    if not guess.isdigit():
        print("Oops! Try a real number next time")
        continue
    if guess <='0':
        print("Oops! Try number larger than zero next time")
        continue
    if guess > '30': 
        print("Oops! Try number smaller than 30 next time")
        continue
    
    guess=int(guess)
    
    if guess==the_number:
        print("Well done! You got it")
        break
    elif guess>the_number:
        print("mmm, try a smaller one")
    else:
        print("mmm, try a greater one")

    attempts -=1 

if attempts == 0:
    print("sorry, you failed!")


