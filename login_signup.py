import sys
import os

# Clear screen (Windows safe)
os.system("cls" if os.name == "nt" else "clear")

myuserdb = [
    {'username': 'mohit', 'password': '1234', 'phone': 6373453454, 'gmail': 'mohit@gmail.com', 'school': 'clc alwar'},
    {'username': 'ronak', 'password': 'ronak123', 'phone': 8998293842, 'gmail': 'sjpw@gmail.com', 'school': 'vps alwar'},
    {'username': 'Akhil', 'password': 'DEVIL', 'phone': 7737453456, 'gmail': 'donk@gmail.com', 'school': 'aps alwar'}
]

def login():
    print("=======================================================")
    print("======================== LOGIN =========================")
    print("=======================================================")

    name = input("Enter username: ")
    password = input("Enter password: ")

    login_status = False

    for user in myuserdb:
        if user["username"] == name and user["password"] == password:
            login_status = True
            break

    if login_status:
        print(" Login successful")
    else:
        print(" Login denied. First create an account")


def signup():
    print("=======================================================")
    print("======================== SIGNUP ========================")
    print("=======================================================")

    while True:
        uname = input("Type unique username: ")

        exists = False
        for user in myuserdb:
            if user["username"] == uname:
                exists = True
                print(" Username already exists")
                break

        if not exists:
            password = input("Type password: ")

            # Safe phone input
            while True:
                try:
                    phone = int(input("Type phone number: "))
                    break
                except:
                    print("Enter valid number")

            gmail = input("Type gmail: ")
            school = input("Type school name: ")

            myuserdb.append({
                "username": uname,
                "password": password,
                "phone": phone,
                "gmail": gmail,
                "school": school
            })

            print(" User added successfully")
            break


# Safe argument handling
if len(sys.argv) < 2:
    print("Usage: python file.py login/signup")
else:
    if sys.argv[1].lower() == "login":
        login()
    elif sys.argv[1].lower() == "signup":
        signup()
    else:
        print("Invalid option. Use login or signup.")