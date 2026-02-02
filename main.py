from contact_book_project.contact_book_project.functions import *

def main():


    while True:
        print('1. Show users\n'
              '2. Add user\n'
              '3.Search user\n'
              '4. Exit\n')
        choise = input("Choose option:")
        if choise == '1':
            show_all()
        if choise == '2':
            name = input("Enter name:")
            phone = input("Enter phone number:")
            add_user({"name":name,"phone":phone})
        if choise == '3':
            search_user()
        if choise == '4':
            break


main()