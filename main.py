import os 

def todolist():
    pass
def About():
    pass
def TimeAndDate():
    pass
def Exit():
    pass



selection = 0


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
    
    selection = int(input("_> "))
    
    match selection:
        case 1:
            todolist()
        case 2:
            About()
        case 3:
            TimeAndDate()
        case 4:
            break
        case _:
            print("Incorrect value")

def todolist():
    while selection != 0:
        print("      =============")
        print("     ===To-do list===")
        print("      =============")
        print("\n")
        print("0. Back")
        print("1. Add a reminder")
        print("2. Delete a reminder")
        print("\n")
        print("Reminders: ")

        selection = int(input("_> "))

        match selection:
            case 0:
                return
            

    

def About():
    print("Meow")

def TimeAndDate():
    print("Meow2")
