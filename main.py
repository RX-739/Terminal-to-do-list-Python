from datetime import datetime
import time
import select
import sys
import os

#This is to make the input thingy better 
#try:
    #selection = int(input("_> "))
#except ValueError:
    #print("Please enter a number!")
    #continue
#--------------------------------------------
#And this to make the clear to work on windows, mac, and linux.
#def clear():
    #os.system("cls" if os.name == "nt" else "clear")
#---------------------------------------------

selection = 0

def todolist(reminders):

    selection = -1
    rows = 10
    # class reminderCount:
    #    count = 0
    number = 0
    delete_selection = None




    while selection != 0:
        print("      =============")
        print("     ===To-do list===")
        print("      =============")
        print("\n")
        print("0. Back")
        print("1. Add a reminder")
        print("2. Delete a reminder\n")
        print("Reminders: \n")

        for i, item in enumerate(reminders, start=1):
            print(f"{i}. {item}")

        try:
            selection = int(input("_> "))
        except ValueError:
            print("Please enter a number!")
            os.system("clear")
            continue

        match selection:
            case 0:
                os.system("clear")
                return
            case 1:
                if len(reminders) < rows:
                   text = input("Type a reminder (No more than 100 characters): ")
                   reminders.append(text[:100])
                   os.system("clear")
                else:
                    print("Reminder list is full!")
            case 2:
                if len(reminders) > 0:
                    print("What reminder do you want to delete")
                    

                    try:
                        delete_selection = int(input("Number: "))
                        os.system("clear")
                    except ValueError:
                        os.system("clear")
                        continue # redraw the menu

                    if 1 <= delete_selection <= len(reminders):
                        reminders.pop(delete_selection - 1)
                    else: 
                        print("Invalid reminder number")
                        
                else: 
                    print("There are no rmeinders to delete!")
                    
            

    

def About():
    while True:
        print("      =============")
        print("     =====About=====")
        print("      =============")
        print("[0] Back\n");
        print("\n");
        print("Welcome to the Terminal to-do project in Python!\n");
        print("\n");
        print("This is my first project that im doing that\n");
        print("involved minimal help from outside sources,\n");
        print("and is inside of python.\n");
        print("This is really just a copy to see if can take C code \n");
        print("and transition it into Python, so yea :3\n");
        print("\n");
        print("Hope you like it! :3\n");

        try:
            selection = int(input("_> "))
        except ValueError:
            os.system("clear")
            print("Please enter a number!")
            continue

        if selection == 0:
            os.system("clear")
            return

def TimeAndDate():
    print("      =============")
    print("     ==Date & Time==")
    print("      =============")
    print("[0] Back\n")

    while True:
        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d | %I:%M:%S %p")

        print(f"\r{current_time}", end="", flush=True)

        if select.select([sys.stdin], [], [], 1)[0]:
            selection = input()

            if selection == "0":
                os.system("clear")
                return


reminders = []
selection = -1

while selection != 4:
    print("      =============")
    print(" ==Terminal to-do list==")
    print("      =============")
    print("\n")
    print("1. To-do list")
    print("2. About")
    print("3. Time And Date")
    print("4. Exit")
    print("\n")
    
    try:
        selection = int(input("_> "))
    except ValueError:
        print("Please enter a number!")
        os.system("clear")
        continue
    
    match selection:
        case 1:
            os.system("clear")
            todolist(reminders)
        case 2:
            os.system("clear")
            About()
        case 3:
            os.system("clear")
            TimeAndDate()
        case 4:
            os.system("clear")
            break
        case _:
            print("Incorrect value")

