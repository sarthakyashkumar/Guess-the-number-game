import random
a=random.randrange(0,100)
count=1
print("Welcome to the guessing game.\nYou will be guessing the number.")
b=int(input("Enter your Guess:"))

while (a!=b):
    if b>a:
        print("Lower the number")
    elif b<a:
        print("Increase the number")
    b=int(input("Enter your next guess:"))
    count+=1

print(f"Congratulations you guessed the right number in {count} attempts")

