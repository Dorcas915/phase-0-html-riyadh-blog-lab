from lib.models.user import User
from lib.models.movie import Movie

current_user = None

def setup():
    User.create_table()
    Movie.create_table()

def register():
    username = input("Enter username: ")
    password = input("Enter password: ")
    user = User(username, password)
    if user.save():
        print("Registration successful!")
    else:
        print("Username already exists.")

def login():
    global current_user
    username = input("Username: ")
    password = input("Password: ")
    user = User.login(username, password)
    if user:
        current_user = username
        print(f"Welcome, {username}!")
    else:
        print("Invalid username or password.")

def add_movie():
    if not current_user:
        print("You must login first.")
        return
    title = input("Movie title: ")
    year = input("Year: ")
    movie = Movie(title, year, current_user)
    movie.save()
    print(f"{title} added to your movies.")

def list_movies():
    if not current_user:
        print("You must login first.")
        return
    movies = Movie.list(current_user)
    if not movies:
        print("No movies found.")
    for m in movies:
        print(f"{m[0]} ({m[1]})")

def search_movies():
    if not current_user:
        print("You must login first.")
        return
    title = input("Search title: ")
    results = Movie.search(title, current_user)
    if not results:
        print("No movies found.")
    for m in results:
        print(f"{m[0]} ({m[1]})")

def delete_movie():
    if not current_user:
        print("You must login first.")
        return
    title = input("Movie title to delete: ")
    Movie.delete(title, current_user)
    print(f"{title} deleted.")

def exit_program():
    print("Goodbye!")
    exit()
