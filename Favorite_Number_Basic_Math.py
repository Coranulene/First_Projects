#Favorite Number Program
import time
import os

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

clear_terminal()

while True:
    try:
        num = ""
        num = float(input("What is your favorite number?\n> "))
        if isinstance(num, float):
            break
    except ValueError:
        print("That is not a valid number. Please enter a numeric value.")
        time.sleep(2)
        clear_terminal()

str_num = num

clear_terminal()

print("Ok; I see that your favorite number is: ", num + "\n> ")
time.sleep(1)

print("Now let's do some math with it.")
time.sleep(3)

Math_Operator = input("What math operation would you like to do? (A = Add, B = Subtract, C = Multiply, D = Divide)\n> ").lower()

while Math_Operator not in ["A", "a", "B", "b", "C", "c", "D", "d"]:
    Math_Operator = input("That is not a valid option.  Please choose A, B, C, or D.\n> ").lower()
    
if Math_Operator == "a":
    clear_terminal()
    print("Ok, it looks like you want to do addition.  Let's get started.")
    time.sleep(2)
    num2 = input("Let's add to your favorite number.  What should I add?\n> ")
    str_num2 = float(num2)
    print("And the total is: ")
    time.sleep(1)
    print("...")
    time.sleep(1)
    print(num, "+", num2, "=", str_num + str_num2)
    time.sleep(3)
    print("Thanks for playing!")
    time.sleep(5)
    clear_terminal()

elif Math_Operator == "B" or Math_Operator == "b":
    clear_terminal()
    print("Ok, it looks like you want to subtract .  Let's get started.")
    time.sleep(2)
    num2 = input("Let's subtract from your favorite number.  What should I subtract?\n> ")
    str_num2 = float(num2)
    print("And the total is: ")
    time.sleep(1)
    print("...")
    time.sleep(1)
    print(num, "-", num2, "=", str_num - str_num2)
    time.sleep(3)
    print("Thanks for playing!")
    time.sleep(5)
    clear_terminal()

elif Math_Operator == "C" or Math_Operator == "c":
    clear_terminal()
    print("Ok, it looks like you want to multiply .  Let's get started.")
    time.sleep(2)
    num2 = input("What number should I use for multiplication?\n> ")
    str_num2 = float(num2)
    print("And the total is: ")
    time.sleep(1)
    print("...")
    time.sleep(1)
    print(num, "x", num2, "=", str_num * str_num2)
    time.sleep(3)
    print("Thanks for playing!")
    time.sleep(5)
    clear_terminal()

elif Math_Operator == "D" or Math_Operator == "d":
    clear_terminal()
    print("Ok, it looks like you want to divide .  Let's get started.")
    time.sleep(2)
    num2 = input("What number should I use for division?\n> ")
    str_num2 = float(num2)
    print("And the total is: ")
    time.sleep(1)
    print("...")
    time.sleep(1)
    print(num, "/", num2, "=", str_num / str_num2)
    time.sleep(3)
    print("Thanks for playing!")
    time.sleep(5)
    clear_terminal()

