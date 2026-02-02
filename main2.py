from functions2 import *



def main():
    contacts = load_contacts()

    while True:
        print('1. Show users\n'
              '2. Add user\n'
              '3. Search user\n'
              '4. Delete user\n'
              '5. Exit\n')
        choise = input("Choose option:")
        if choise == '1':
            show_all(contacts)
        if choise == '2':
            add_user(contacts)
        if choise == '3':
            search_user(contacts)
        if choise == '4':
            delete_user(contacts)
        if choise == '5':
            break


main()