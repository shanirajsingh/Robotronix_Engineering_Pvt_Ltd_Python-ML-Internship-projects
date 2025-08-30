
import os
# user_name = input("Enter your name:")
# print(f"***{user_name} Welcome to Phonebook Management System ***")
contacts = {}
f = open("contacts.txt","r")
list1  = f.readlines()
for i in list1:
    list2 = i.split(sep='=')
    print(list2)
    contacts[list2[0]] = list2[1]
f.close()

# Function to clear screen
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


while True:
    print('Enter 1 to add new contact')
    print('Enter 2 to search contact')
    print('Enter 3 to show all contacts')
    print('Enter 4 to delete any contact')
    print('Enter 5 to edit any contact')
    print('Enter 6 to Exiting the program')
    choice = input('Enter choice')
    if choice == '1':
        clear_screen()
        print("add new contact")
        while(True):
            name = input(("Enter Name:")).strip().title()
            number = input("Enter Contact Number:")
            contacts[name] = number+'\n'
            print(f"   Name   | Contact No.")
            print("-".center(25,"-"))
            print(f"{name:<10}|{number:^12}")
            print("-".center(25,"-"))
            print(f"Added successfully")
            x = input("Would you like to add another contact[Y/N]:")
            if "Y" == x.upper():
                continue    
            else:
                f.close()
                break


    elif choice == '2':
        clear_screen()
        print("search contact")
        while(True):
            flag = 0
            name = input(("Enter Name for search:")).strip().title()
            print(f"   Name   | Contact No.")
            print("-".center(25,"-"))
            for i in contacts.keys():    
                if i.startswith(name): 
                    print(f"{i:<10}|{contacts[i]:^12}")
                    flag+=1
            print("-".center(25,"-"))
            if flag == 0:
                print("This Contact was not found")
            x = input("Would you like to Search another contact[Y/N]:")
            if "Y" == x.upper():
                continue    
            else:
                break
        
        
    elif choice == '3':
        clear_screen()
        print("All Contacts")
        print(f"     Names     | Contact Nos.")
        print("-".center(30,"-"))
        for i,j in sorted(contacts.items()):
            print(f"{i:<15}|{j:<14}")
        print("-".center(30,"-"))
        

    elif choice == '4':
        clear_screen()
        print("Delete any contact")
        while(True):
            name = input(("Enter Name:")).strip().title()
            if name in contacts.keys():
                del_cont = contacts.pop(name)
                print(f"   Name   | Contact No.")
                print("-".center(25,"-"))
                print(f"{name:<10}|{del_cont:^12}")
                print("-".center(25,"-"))
                print(f"Deleted successfully")
            else:
                print("This Contact was not found")
            
            x = input("Would you like to Delete another contact[Y/N]:")
            if "Y" == x.upper():
                continue    
            else:
                break
            

    elif choice == '5' :
        clear_screen()
        print ("Edit any contact")
        while(True):
            name = input(("Enter Name:")).strip().title()
            if name in contacts.keys():
                print(f"   Name   | Contact No.")
                print("-".center(25,"-"))
                print(f"{name:<10}|{contacts[name]:^12}")
                print("-".center(25,"-"))
                new_name = input("Enter New Name:").strip().title()
                new_number = input("Enter New Contact No.:")
                contacts.pop(name)
                contacts[new_name] = new_number
                print(f"   Name   | Contact No.")
                print("-".center(25,"-"))
                print(f"{new_name:<10}|{new_number:^12}")
                print("-".center(25,"-"))
                print(f"Edited successfully")
            else:
                print("This Contact was not found.")
            x = input("Would you like to add another contact[Y/N]:")
            if "Y" == x.upper():
                continue    
            else:
                break


    elif choice == '6':
        print('Exiting the program...')
        f = open("contacts.txt","w")
        for name,contact in sorted(contacts.items()):
            f.write(f"{name:<15}={contact}")
        f.close()
        break

    else:
        print('Choose the correct option from menu')
    