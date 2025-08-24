#Favorite Number Program
import time
import os

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

clear_terminal()

num = input("What is your favorite number?\n> ")
str_num = float(num)

clear_terminal()

print("Ok; I see that your favorite number is: ", num + "\n> ")
time.sleep(3)

print("Now let's do some math with it.")
time.sleep(3)

num2 = input("Let's add to you favorite number.  What should I add?\n> ")
str_num2 = float(num2)

print("And the total is: ")
time.sleep(1)
print("...")
time.sleep(1)
print(str_num + str_num2)