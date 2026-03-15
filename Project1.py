'''
Ryan Farragher 00335162
Project 1
CIS 153
This program simulates a user login and management system
'''

import random


#Opens the user data txt file and creates a dictionary for use
def load_user_data():
    #Opens the user data txt file
    userFile = open("user_data.txt")
    userDataDict = {}

    for line in userFile:
    #Builds a dictionary based on the text file
        line = line.rstrip()
        tempList = line.split(":")

        if len(tempList) > 1:
            userDataDict[tempList[0]] = tempList[1]

    userFile.close()
    return userDataDict

#Prompts user for their username
def get_username():

    print("Username:\n")
    username = input()
    return username

#Prompts a user for a password and verifies it against the password requirements
def get_password():


    attempts = 5
    while attempts > 0:
        print("Password (Seven character min. Forbidden chars: !@$:?):\n")
        password = input()
        print("Confirm Password:\n")
        passwordConfirm = input()

        if password == passwordConfirm and test_valid_password(password):
            return password

        elif password != passwordConfirm:
            attempts -= 1
            print(f"Passwords do not match, try again, you have {attempts} attempts remaining\n")


        elif test_valid_password(password) == False:
            attempts -= 1
            print(f"Invalid password, try again, you have {attempts} attempts remaining\n")

    print("Password attempt limit reached, bye bye")



    return


#Tests if a password uses forbidden characters and is long enough
def test_valid_password(userPass,forbidden='!@$:?',minLength=7):
    if len(userPass) < minLength:
        return False
    for x in userPass:
        if x in forbidden:
            return False
    return True

#Takes a string password and alters it based on the problems set directions
def encrypt_password(userPass):

    #Variables for the new string
    first = userPass[0]
    last = userPass[-1]
    newPass = last + userPass[1:-1] + first

    #Replacing the designated characters
    newPass = newPass.replace('i','!')
    newPass = newPass.replace('S','$')
    newPass = newPass.replace('J','?')
    newPass = newPass.replace('a','@')

    return newPass

#Generates a username based on an employee's name and four random digits
def create_username(name):
    names = name.split(' ')

    username = names[0][0].lower() + names[1].lower()
    count = 0
    while count < 4 :
        username = username + str(random.randint(0,9))
        count += 1

    return username

#Check a user's credentials against the user data
def check_user(username,userPass):

    encryptPass = encrypt_password(userPass)

    if username in user_data:
        if encryptPass == user_data[username]:
            return True


    return False

#Displays the main menu of the program
def display_main_menu():
    print("What would you like to do?")
    print("1: Login\n2: Create Account\n3: Quit")

    choice = int(input())

    while choice != 1 and choice != 2 and choice != 3:
        print("Invalid Choice, pick from the options below")
        print("1: Login\n2: Create Account\n3: Quit")
        choice = int(input())


    return choice

#Function to handle the login processes

def login(user,user_pass):

    if user not in user_data:
        user = 'Unknown User'

    elif check_user(user,user_pass):
        write_to_log(user,"OK")
        print(f'Successfully logged in as: {user}')
        return True

    print("Login failed")

    write_to_log(user,"BAD PASS")
    return False

#Required funtion for adding users
def add_user(new_user,new_pass):

    user_data[new_user] = encrypt_password(new_pass)
    write_to_log(new_user, "NEW USER")


    return


#Function to handle the account creation process
def create_account():

    print('Welcome to account creation!')

    #Makes users follow directions
    invalid = True
    while invalid:
        print("Please input your full name like \'John Smith\'")
        name = input()
        if len(name) > 1 and ' ' in name:
            invalid = False

    new_user = create_username(name)
    new_pass = get_password()

    if new_pass == None:
        print("Account creation failed :(")
        return

    add_user(new_user,new_pass)

    print(f'Success, your account has been created!\nUsername:{new_user} Password: {new_pass}')

    return

#Saving the user data to the txt
def save_user_data():

    user_data_file = open("user_data.txt",'w')

    for user in user_data:

        user_data_file.write(f'{user}:{user_data[user]}\n')

    return

#Function to handle the quitting actions
def program_quit():

    save_user_data()
    print('Program closing, goodbye!')

    return


#Function for writing to the log
def write_to_log(username,status):

    log_file = open('log.txt','a')

    log_file.write(f"{username}::{status}\n")

    log_file.close()
    return

#Prints the log to the terminal
def print_log():
    logfile = open("log.txt",'r')

    for line in logfile:
        if len(line) > 0:
            print(line)

    logfile.close()

    return

#Displays the menu for functions a logged in user can access
def display_user_menu():

    user_choice = 0
    while user_choice != 1 and user_choice !=2 and user_choice !=3:
        print('Print log: 1\nUpdate Password: 2\nMain Menu: 3')
        user_choice = int(input('Pick a valid option:\n'))

    return user_choice

#Allows a logged in user to change their password
def update_password(user):

    new_pass = get_password()

    while new_pass == None:
        print('Try again, please read the directions carefully.')
        new_pass = get_password()

    user_data[user] = encrypt_password(new_pass)


    print("Success, password has been updated")
    write_to_log(user,"UPDATE")

    return



#Loading in the user information
user_data = load_user_data()

#Main Program flow
user_choice = 0

while user_choice != 3:

    user_choice = display_main_menu()

    #User Login
    if user_choice == 1:
        current_user = get_username()
        current_pass = get_password()

        if login(current_user,current_pass):

            logged_in_choice = 0
            #Menu for user based functions
            while logged_in_choice !=3:


                logged_in_choice = display_user_menu()

                if logged_in_choice == 1:
                    print_log()

                elif logged_in_choice == 2:
                    update_password(current_user)


    elif user_choice == 2:
        #Account Creation
        create_account()

program_quit()
