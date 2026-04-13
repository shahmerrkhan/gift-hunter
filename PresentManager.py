"""
Name: Muhammad Shahmeer Khan
Title: Gift Hunter
Date Due: 19 Dec, 2025
Description: Gift Hunter is a program that lets users create, manage, search through lists 
which has information such as names, present and store names, making it easy to plan and track presents 
for different people and stores.
"""
import os

def presentNumber(listname):
    """
    Description - Counts how many gift are stored in the list and tells the user how many presents they need to buy.

    Parameters:
    listname - The name of the file that contains the gift list data.
    
    """
    #Open List
    list = open(listname, "r")
    
    # Declare Variable to count
    count = 0
    while True: 
        # Read Lines 
        name = list.readline().strip()
        if name == "":
            break
        present = list.readline().strip()
        store = list.readline().strip()
        count += 1
    print()
    print("You need to buy {} present(s)".format(count))

    #Close List
    list.close()
    print()

# Get Yes or No (Y/R) Function
def getYorN(question): 
    """ Description - Asks the user with a yes or no question and keeps asking until a valid response ('y' or 'n') is entered.
            
        Argument:
        question - the question to display to the user

        Returns:
        response - The input/response that the user gives
    """

    # Keep looping until the user enters a valid response
    while True: 

        # Ask the user the question and convert input to lowercase
        response = input(question + " (y/n): ").lower() 

        # Check if the response is valid
        if response == "y" or response == "n": 
            return response 
        else: 
            # Display error message for invalid input
            print("Invalid input, please enter 'y' or 'n'.") 

# Function ValidVal to get a number in a certain range
def validVal(num1, num2):
    """
    Description - Asks the user for a number in a specfic range but dosent let the user enter a value outside the range

    Arguments: 
    Num1 - Lowest Number that the user can not exceed 
    Num2 - Highest Number that the user can not exceed

    Returns: 
    Value - the input number of the user
    """
    #Ask for input
    while True:
        try:
            value = int(input("Enter your choice: "))
            if value < num1 or value > num2:
                raise ValueError("Invalid Object")
            break
        except ValueError:
            print("Invalid Value")
    return value

# Making a New List
def makeNewList():
    """ Description - Asks the User for a filename that is stored in the variable 'listname' which is further used as an input for 
    different functions. If listname is empty, automatically selects 'presents.txt'. Adds .txt at the end if not added. If user enters 
    a listname that does not exist, it makes it for them and writes data to it

    Returns - listname 
    """

    # Ask for List Name
    listname = input("Enter Your List Name (Leave Blank to select presents.txt): ")
    
    # If Listname == "", open presents.txt
    if listname == "":
        listname = "presents.txt"

    # Add .txt if not its not at the end of the listname
    elif not listname.endswith(".txt"):
        listname += ".txt"

    print()

    # Making a New List if it dosent exist already
    if os.path.exists(listname) == False:
        print("List Does Not EXIST! However we will make you one!")
        print("Your new list will be {}".format(listname))
        print()
        print("Please Enter Data into the New List")
        writeToFile(listname)

    #Return List
    return listname

#Writing to the new file
def writeToFile(listname):
    """ 
    Description - As the user has created a new list, he/she will write data to it. The function asks the user for the name of the person, 
    gift to buy as well as store where the product is available. Also tells the the user the number of gifts he needs to buy.

    Returns:
    response (n) - If user does not wish to continue to write to the list, it will break out of the function

    Parameters:
    listname -  The name of the list that the user wants to write data to
    """

    #Tell user if they want to write to a file it will delete the previous stuff in the file:
    print()
    response = getYorN("Writing to a file will erase all previous data. Do you still wish to continue")
    # If user does not want to continue, Break out of function
    if response == "n":
        print()
        print("Going back to main Menu!")
        print()
        return
    # If yes, go on with the function
    else: 
        print("Starting to Write to File!")

    print()

    #Open list
    list = open(listname, "w")

    #Start Loop
    while True: 

        #Ask user for name
        name = str(input("Enter Name of the person you want to buy a gift for, Enter 'STOP' to end: ")).strip().upper()
        if name == "STOP":
            break

        # If the section is empty dont let the user continue
        elif name == "":
                while True: 
                    name = str(input("Please Enter a valid name. This section can not be empty, Enter 'STOP' to end : ")).upper()
                    if name != "":
                        break
                if name == "STOP":
                        break
                    

        #Ask for present and store name
        present = str(input("What present do you wish to buy: ")).strip().upper()
        # Dont let the user continue if they want to leave the section for present empty
        if present == "":
            while True:
                present = str(input("Please Enter a Valid Present. This section can not be empty: ")).upper()
                if present != "":
                    break
        # Dont let the user continue if they want to leave the section for store empty
        store = str(input("Name of store where you may find the present: ")).strip().upper()
        if store == "":
            while True:
                store = str(input("Please Enter a Valid Store Name. This section can not be empty: ")).upper()
                if store != "":
                    break

        #Write to the file
        list.write(name + "\n")
        list.write(present + "\n")
        list.write(store + "\n")

    #Close List
    list.close()
    print()

    # Telling the user how many items are in the list
    presentNumber(listname)
    
    # Pressing Enter to continue further or back to main menu
    print()
    input("Press [ENTER] to continue and return back to Main Menu:")

# Function to Display List Contents
def displayList(listname):
    """
    Description - Displays all the contents of the file in 'Name Present Store' Format. Also tells the the user the number of gifts he
    needs to buy.

    Parameters:
    listname - The name of the list that the user wants to display content from
    """

    print()
    #Open List
    list = open(listname, "r")

    # Declaring Variable to Count and pause after 20
    count = 0
    pause_counter = 0

    #Display Format
    print("{:<10}{:<25}{:<15}".format("Name", "Present", "Store"))
    print("-" * 70)

    #Reading Lines and displaying 
    while True:
        name = list.readline().strip()
        if name == "":
            break
        present = list.readline().strip()
        store = list.readline().strip()
        count += 1
        pause_counter += 1

        if pause_counter == 20:
            print()
            input("Press Enter to continue...")
            pause_counter = 0
            print()

        print("{:<10}{:<25}{:<15}".format(name, present, store))

    # Telling the user how many items are in the list
    presentNumber(listname)
    
    # Pressing Enter to continue further or back to main menu
    print()
    input("Press [ENTER] to continue and return back to Main Menu:")


# Function to Append to the list
def addToList(listname):
    """ 
    Description - The function asks the user for the name of the person, gift to buy as well as store where the product is 
    available and adds it to the end of the List. Also tells the the user the number of gifts he needs to buy.

    Parameters:
    listname - The name of the list that the user wants to add further data to
    """

    print()
    
    #Open list
    list = open(listname, "a")

    #Start Loop
    while True: 

        #Ask user for name
        name = str(input("Enter Name of the person you want to buy a gift for, Enter 'STOP' to end: ")).strip().upper()
        if name == "STOP":
            break

        # If the section is empty dont let the user continue
        elif name == "":
                while True: 
                    name = str(input("Please Enter a valid name. This section can not be empty, Enter 'STOP' to end : ")).upper()
                    if name != "":
                        break
                if name == "STOP":
                        break
                    

        #Ask for present and store name
        present = str(input("What present do you wish to buy: ")).strip().upper()
        # Dont let the user continue if they want to leave the section for present empty
        if present == "":
            while True:
                present = str(input("Please Enter a Valid Present. This section can not be empty: ")).upper()
                if present != "":
                    break
        # Dont let the user continue if they want to leave the section for store empty
        store = str(input("Name of store where you may find the present: ")).strip().upper()
        if store == "":
            while True:
                store = str(input("Please Enter a Valid Store Name. This section can not be empty: ")).upper()
                if store != "":
                    break
                
        #Write to the file   
        list.write(name + "\n")
        list.write(present + "\n")
        list.write(store + "\n")

    #Close File
    list.close()
    print()

    # Telling the user how many items are in the list
    presentNumber(listname)
    
    # Pressing Enter to continue further or back to main menu
    print()
    input("Press [ENTER] to continue and return back to Main Menu:")

# Function to Delete from the list
def deleteFromList(listname):
    """
    Description - Removes items from the gift list file. The user can either delete all gifts for a specific person 
    or delete one specific gift for that person. Also tells the the user the number of gifts he needs to buy.

    Argument:
    listname - the name of the file to remove items from
    """
    print()

    # Give instructions
    print("Please Select from the options below")
    print("1. Delete everything that you dont plan on buying for someone")
    print("2. Only Delete a certain item you are planning on not buying ")
    
    # Ask for choice
    print()
    choice = validVal(1,2)
    
    # Option 1 Selected
    if choice == 1:

        # Declaring Variables to Error Trap and to see how many times the name is being deleted
        count = 0
        printed = False
       
        # Ask user for the name to delete
        NameToDelete = str(input("Enter a name you want to delete: ")).strip()

        # Open temp.txt and list selected by user

        temp = open("temp.txt", "w")
        list = open(listname, "r")

        # Read the lines of the list selected by user
        while True: 
            name = (list.readline()).strip()

            # When the readline reaches the end, break the loop
            if name == "":
                break

            present = (list.readline()).strip()
            store = (list.readline()).strip()

            # Skip if it matches
            if name.lower() == NameToDelete.lower():
                printed = True
                count +=1 
                # Deletion complete message
                print()
                print("Deleted Successfully {} time(s).".format(count))
                continue
                    
            # Write to a new file
            temp.write(name + "\n")
            temp.write(present + "\n")
            temp.write(store + "\n")

        # AFTER the loop finishes checking everything
        if printed == False:
            print()
            print("Delete Unsuccessful! Please Input Correct Values from the List!")
            print()

        # Close File
        list.close()
        temp.close()
        
        # Delete Old list and rename temp.txt as 'listname'
        os.remove(listname)
        os.rename("temp.txt", listname)

        # Telling the user how many items are in the list
        presentNumber (listname)
    
        # Pressing Enter to continue further or back to main menu
        print()
        input("Press [ENTER] to continue and return back to Main Menu:")

    # Option 2 Selected
    
    elif choice == 2:

        # Declaring Variables to Error Trap
        printed = False

        print()
        NameToDelete = str(input("Enter a name of the person you dont want to buy a gift for: ")).strip()
        PresentToDelete = str(input("Enter the gift you dont want to buy: "))

        # Open temp.txt and list selected by user

        temp = open("temp.txt", "w")
        list = open(listname, "r")

        # Read the lines of the list selected by user
        while True: 
            name = (list.readline()).strip()
            if name == "":
                break
            present = (list.readline()).strip()
            store = (list.readline()).strip()

            # Skip if it matches
            if name.lower() == NameToDelete.lower() and present.lower( ) == PresentToDelete.lower():
                printed = True
                # Deletion complete message
                print("Deleted Successfully")
                print()
                continue

            # Write to a new file
            temp.write(name + "\n")
            temp.write(present + "\n")
            temp.write(store + "\n")

        # AFTER the loop finishes checking everything
        if printed == False:
            print()
            print("Delete Unsuccessful! Please Input Correct Values from the List!")
            print()

        # Close File
        list.close()
        temp.close()
        
        # Delete Old list and rename temp.txt as 'listname'
        os.remove(listname)
        os.rename("temp.txt", listname)

        # Telling the user how many items are in the list
        presentNumber(listname)
    
        # Pressing Enter to continue further or back to main menu
        print()
        input("Press [ENTER] to continue and return back to Main Menu:")

# Function to Clear Everything from the List
def clearList(listname):
    """
    Description - Clears all contents of the specified list file after user confirmation

    Argument:
    listname - the name of the file to be cleared
    """

    response = getYorN("Are you sure you want to clear your list? This will erase all exisiting data")
    if response == "y":
        
        # Create and Open a temp list but close afterwards
        temp = open("temp.txt", "w")
        temp.close()
        
        # Delete Old list and rename temp.txt as 'listname'
        os.remove(listname)
        os.rename("temp.txt", listname)

        # Show message that the list has been cleared
        print()
        print("File Successfully Cleared!")

    # If 'n', dont clear
    elif response == "n":
        print()
        print("Redirecting back to main program!")

    # Pressing Enter to continue further or back to main menu
    print()
    input("Press [ENTER] to continue and return back to Main Menu:")
    
    

def searchThroughList(listname):
    """
    Description: - Allows the user to search through a gift list file either by
    1. A person's name to see all presents to buy for them or by a store name. Also tells the user where can you buy that specific present
       for the person
    2. To see all items to buy from that store. It also tells the user that "x" present is for "y" person

    Argument:
    listname - the name of the file that contains the gift list data
    """

    # Provide Options
    print()
    print("Select from the Options below: ")
    print("1. Search through the list for a certain person's name (to see what to buy them)")
    print("2. For a store (To buy all the items when you are in the store)")

    # Ask for Choice
    choice = validVal(1,2)

    # Option 1
    if choice == 1:
        
        print()

        # Declare Variables
        printed = False

        # Open List
        list = open(listname, "r")

         # Ask user for the person's name
        SearchName = (input("Enter name of someone who you want to search for: ").strip())
        while True: 

            # Read Lines
            name = (list.readline().strip())
            if name == "":
                break
            present = (list.readline().strip())
            store = (list.readline().strip())

            # Printing the presents that needs to be bought
            if name.lower() == SearchName.lower():
                if printed == False:
                    print("You need to buy the following items for {}:".format(SearchName))
                    printed = True
                print()
                print(present)
                print("{} can be found at {}".format(present, store))
                

        if printed == False:
            print()
            print("No items found for", SearchName)

        # Pressing Enter to continue further or back to main menu
        print()
        input("Press [ENTER] to continue and return back to Main Menu:")

        # Close File
        list.close()

        print()
    
    # Choice 2
    if choice == 2:
        
        print()

        # Open List
        list = open(listname, "r")
        
        # Declare Variables
        Found = False

        # Asking user for store
        CurrentStore = input("Input name of the store you are currently in: ")

        while True:
            
            # Read Lines

            name = list.readline().strip()
            if name == "":
                break
            present = list.readline().strip()
            store = list.readline().strip()

            if CurrentStore.lower() == store.lower():
                if Found == False:
                    print("You need to buy the following items: ")
                    Found = True
                print()
                print(present)
                print("{} is for {}".format(present, name))
                

        if Found == False:
            print()
            print("There are no presents to be bought from {} store".format(CurrentStore))
            

        # Pressing Enter to continue further or back to main menu
        print()
        input("Press [ENTER] to continue and return back to Main Menu:")

        # Close List
        list.close()

        print()


def switchList(current_list):
    """ Description: Allows the user to switch to a different gift list file. The function asks the user to enter a new list name. 
    If the file already exists, it switches to that list. If the file does not exist, the user is given the option to create a new
    list with that name or continue using the current list that was already in use.

    Parameters:
    current_list - The filename of the list currently being used in the program.

    Returns:
    new_list - the name of the new list file if the user switches or creates one
    or 
    current_list - the original list file if the user chooses to keep using it
    """

    # Start a Loop
    while True:
        # Ask for Listname
        new_list = input("Please Enter a list name you want to switch to: ")
        
        # Add .txt if not its not at the end of the listname
        if not new_list.endswith(".txt"):
            new_list += ".txt"


        # If Listname Exists
        if os.path.exists(new_list):
            print()
            print("List Exists!")
            print("Your new list will be {}".format(new_list))
            print()
            
            # Pressing Enter to continue further or back to main menu
            input("Press [ENTER] to continue and return back to Main Menu:")
            print()

            # Returns 'new_list' that is the new list that has been exchanged for the previous one
            return new_list
        
        # If List does not exist
        else:   
            print()
            print("List does not exist!!!")
            print()
            print("Please Select from one of the options below:")
            print("1. Create a new list")
            print("2. Continue with existing file") 

            # Ask for choice
            choice = validVal(1,2)
            if choice == 1:
                # Choice 1
                writeToFile(new_list)
                return new_list

            else: 
                # Choice 2
                print()
                print("Using the Existing File")
                print()
                # Pressing Enter to continue further or back to main menu
                input("Press [ENTER] to continue and return back to Main Menu:")
                print()

                # Returns "current_list' and continues using the list provided at the start of the program
                return current_list
            
                

                

#                                                           --------------
#                                                            Main Program
#                                                           --------------

# Ask for listname
listname = makeNewList()

# Header
print("=" * 40)
print("   Welcome to Shahmeer's Gift Hunter")
print("=" * 40)
print()

while True: 
    # Options
    print("=" * 45)
    print("        🎁 GIFT HUNTER MAIN MENU 🎁")
    print("=" * 45)
    print("\t1. Write to the list")
    print("\t2. Display the list")
    print("\t3. Add more items to the list")
    print("\t4. Delete items from the list")
    print("\t5. Search through the list")
    print("\t6. Clear the list")
    print("\t7. Change list file")
    print("\t8. Exit")
    print("=" * 45)


    # Select Options
    choice = validVal(1,8)
    if choice == 1:
        writeToFile(listname)
    if choice == 2:
        displayList(listname)
    if choice == 3:
        addToList(listname)
    if choice == 4:
        deleteFromList(listname)
    if choice == 5:
        searchThroughList(listname)
    if choice == 6:
        clearList(listname)
    if choice == 7:
        listname = switchList(listname)
    if choice == 8: 
        break

print()
print("****************************************")
print("*  Thank You for Using Gift Hunter!    *")
print("****************************************")