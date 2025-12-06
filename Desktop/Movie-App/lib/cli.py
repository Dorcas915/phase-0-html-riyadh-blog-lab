from lib.helpers import setup, register, login, add_movie, list_movies, search_movies, delete_movie, exit_program

def menu():
    
    print("1. Register")
    print("2. Login")
    print("3. Add Movie")
    print("4. List My Movies")
    print("5. Search Movies")
    print("6. Delete Movie")
    

def main():
    setup()
    while True:
        menu()
        choice = input("> ")
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            add_movie()
        elif choice == "4":
            list_movies()
        elif choice == "5":
            search_movies()
        elif choice == "6":
            delete_movie()
        
        else:
            print("Invalid choice.")
