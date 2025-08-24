import os

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

clear_terminal()

print("This is a 'for' loop example using 'range' function.")
print("syntax: for <variable> is range(num):")
print("In this example, the variable 'n' is defined as 0 and the range is set to 5.\nThis results in a the loop that will run 5 times, with the variable taking values from 0 to 4.\n")

n=0
for n in range(5):
    print(n)
    n+=1
print("Loop is finished")
exit()