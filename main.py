import os 

selection = 0

def todolist():

    selection = -1
    reminders = []
    rows = 10
    class reminderCount:
        count = 0
    number = 0
    delete_selection = None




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

        for i, item in enumerate(reminders, start=1):
            print(f"{i}. {item}")

        selection = int(input("_> "))

        match selection:
            case 0:
                return
            case 1:
                if len(reminderCount) < rows:
                   text = input("Type a reminder (No more than 100 characters): ")
                   reminderCount.append(text[:100])
                else:
                    print("Reminder list is full!")
            case 2:
                if len(reminderCount) > 0:
                    print("What reminder do you want to delete")

                    try:
                        delete_selection = int(input("Number: "))
                    except ValueError:
                        continue # redraw the menu

                    if (delete_selection >= 1 and delete_selection <= reminderCount):
                        reminders.pop(delete_selection - 1)
                    else: 
                        print("Invalid reminder number")
                else: 
                    print("There are no rmeinders to delete!")
            case 3:
                print("what")
            

    

def About():
    print("Meow")

def TimeAndDate():
    print("Meow2")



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

