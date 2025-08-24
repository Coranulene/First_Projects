import os
import time

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

clear_terminal()

print("This is a 'for' loop example using 'range (start, stop, step)' function.")
print("syntax: for <variable> is range(num, num, num):")
print("Giving a range function 1 number will set the stop value, with the start value defaulting to 0 and the step value defaulting to 1.")
print("Giving a rang function 2 numbers will set the start and stop values, with the step value defaulting to 1.")
print("Giving a range function 3 numbers will set the start, stop, and step values.")

start = input("Type 'start' to see an exmaple:\n")

while start not in ["start", "Start"]:
    start = input("That is not a valid option.  Please type 'start' to see an example:\n")

if start == "start" or start == "Start":
    clear_terminal()
    print("In this example, the variable 'n' still needs to be defined prior to the loop.  I picked 0")
    print("We will set the start value in the loop to 1, the stop value to 11, and the step value to 2.")
    print("This results in a the loop that will run 5 times, with the variable taking values from 1 to 9, incrementing by 2 each time.\n")
    print("n=0")
    print("for n in range(1, 11, 2):")
    print("    print(n)")
    print("    n+=1")
    
    n=0
    for n in range(1, 11, 2):
        print(n)
        n+=1
    print("Loop is finished")
    exit()

num = range(1, 11, 2)

for i in num:
    print(i+1)
    time.sleep(0.5)