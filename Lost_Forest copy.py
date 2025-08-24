import time
import os
debug_mode: bool

debug_mode = True

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

def debug_print(message):
    if debug_mode:
        print(message)

clear_terminal()

counter1 = 0
Start_Game = input("Are you brave enough to enter the Lost Forest? (Y/N)\n>").lower().strip()

while True:
    if Start_Game in ["Y", "y", "yes", "N", "n", "no"]:
        break

    clear_terminal()
    Start_Game = input("That is not a valid option.  Please choose Y or N.\n> ").lower().strip()

while True:
    if Start_Game in ["n", "no"]:

        debug_print(f"counter1: {counter1}")

        if counter1 == 3:
            print("The Dragon swoops down and eats you.  You really should have gone into the forest.")
            time.sleep(3)
            clear_terminal()
            exit()    
        else:
            counter1 += 1
        if counter1 == 1:
            Start_Game = input("You see a Dragon circling above you.  It looks hungry. You think you should probably go into the forest.  How about it? (Y/N)\n>").lower().strip()
        else:
            Start_Game = input("The dragon is getting closer; Do you want to go in now? (Y/N)\n>").lower().strip()
    elif Start_Game in ["y", "yes"]:
        break
    else:
        clear_terminal()
        print("That is not a valid option.  Please choose Y or N.")
        Start_Game = "no"
        counter1 -= 1
        time.sleep(2)
        clear_terminal()
        continue

if Start_Game == "y" or Start_Game == "yes":

    debug_print(f"counter1: {counter1}")

    if counter1 > 0:
        print("Good choice.  The Dragon was getting closer.")
        time.sleep(3)
        clear_terminal()
        print("You enter the Lost Forest.  The trees are tall and the light is dim.")
        print("**************************************")
        print("**************************************")
        print("       :)")
        print("**************************************")
        print("**************************************\n")
    if counter1 == 0:
        clear_terminal()
        print("You enter the Lost Forest.  The trees are tall and the light is dim.")
        print("**************************************")
        print("**************************************")
        print("       :)")
        print("**************************************")
        print("**************************************\n")
    time.sleep(1)

direction = input("Do you want to go Forward or Backward? (F/B)\n>")
counter2 = 0
    
while direction not in ["F", "f", "B", "b"]:
    clear_terminal()
    direction = input("That is not a valid option.  Please choose F or B.\n> ")

while direction == "F" or direction == "f": #Note - I could have used a while Ture loop and then the break command to exit the loop, but I just had not learned that yet.
    
    debug_print(f"counter2: {counter2}")

    if counter2 < 3:
        counter2 += 1
        clear_terminal()
        print("You walk deeper into the forest.  The trees seem to be closing in around you.")
        print("**************************************")
        print("**************************************")
        print("            :o")
        print("**************************************")
        print("**************************************\n")
        time.sleep(1)
        direction = input("Do you want to go Forward or Backward? (F/B)\n>")
    elif counter2 == 3:
        counter2 += 1
        clear_terminal()
        time.sleep(1)
        print("Wow!") 
        time.sleep(1)
        print("You are really persistent.  Have you considered going Backward?")
        time.sleep(3)
        print("**************************************")
        print("**************************************")
        print("                  :(")
        print("**************************************")
        print("**************************************\n")
        direction = input("Do you want to go Forward or Backward? (F/B)\n>")
    else:
        clear_terminal()
        print("You are lost forever.  The trees close in around you and you can no longer find your way out.")
        print("**************************************")
        print("**************************************")
        print("                  You Died")
        print("**************************************")
        print("**************************************\n")
        time.sleep(3)
        print("GAME OVER!!")
        time.sleep(3)
        clear_terminal()
        exit()

if direction == "B" or direction == "b":

    if counter1 > 0:
        print("You escape the lost forest.  The Dragon is nowhere to be seen.  You are safe... for now.")
        time.sleep(3)
        print("Thanks for playing The Lost Forest.  GAME OVER!!")
        time.sleep(3)
        clear_terminal()
        exit()
    if counter1 == 0:
        print("You escape the lost forest.  You are safe... for now.")
        time.sleep(3)
        print("Thanks for playing The Lost Forest.  GAME OVER!!")
        time.sleep(3)
        clear_terminal()
        exit()
