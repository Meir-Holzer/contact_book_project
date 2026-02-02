import json


def load_contacts():
    try:
        with open('contacts2.json', 'r') as file:
            arr_users = json.load(file)

    except:
        with open('contacts2.json','w') as file:
            json.dump([], file)
        with open('contacts2.json','r') as file:
            arr_users = json.load(file)
    return arr_users

def dump_contacts(contacts):
    with open('contacts2.json', 'w') as file:
        json.dump(contacts, file, indent=4)


def add_user(arr_users):
        name = input("Enter name:")
        phone = input("Enter phone number:")
        d = {"name":name,"phone":phone}
        try:
            arr_users.append(d)
            dump_contacts(arr_users)
        except:
            dump_contacts([d])




def show_all(user_list):
    try:
       for user in user_list:
           print(user["name"], '--' ,user['phone'])
    except TypeError:
        print("No users")

def search_user(user_list):
    try:
        name = input("Enter name:")
        flag = True
        for user in user_list:
            if user['name'] == name:
                print(f"{name} -- {user['phone']}")
                flag = False
        if flag:
            print("User not found!")
    except TypeError:
        print("No users")

def delete_user(user_list):
    name = input("Enter name to delete:")
    for user in user_list:
        if user['name'] == name:
            user_list.remove(user)
            print("delete succeeded")

