import json


def add_user(d):
    arr_users = []
    try:
        with open('contacts.json', 'r') as file:
            arr_users = json.load(file)
            arr_users.append(d)
        with open('contacts.json', 'w') as file:
            json.dump(arr_users,file,indent=4)
    except:
        try:
            with open('contacts.json', 'w') as file:
                json.dump(d, file)
        except:
            print("Error")


def show_all():
    with open('contacts.json', 'r') as file:
        user_list = json.load(file)
        print(user_list)

def search_user():
    name = input("Enter name:")
    with open('contacts.json', 'r') as file:
        user_list = json.load(file)
        for user in user_list:
            if user['name'] == name:
                print(user)
        else:
                print("User not found!")







