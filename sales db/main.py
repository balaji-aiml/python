import sqlite3
import data as a
conn = sqlite3.connect('users.db')
cursor = conn.cursor()
a.create_sales_table()

def main():
    #user checking
    print("Welcome to the Sales Analysis Tool!")
    print("Please enter your username:")
    username = input().lower()
    #check if user exists in the database
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    if not user:
        print("User not found.")
        return None
    print("Please enter your password:")
    password = input()
    #check if password is correct
    if password != user[2]:
        print("Incorrect password.")
        return None
    print(f"Welcome, {username}!")
    
    while True:
        print("\nWhat would you like to do?")
        print("1. View sales data")
        print("2. Add new sales data")
        print("3. Update existing sales data")
        print("4. Delete sales data")
        print("5. Exit")
        choice = int(input("Enter your choice (1-5): "))
        if choice == 1:
            a.view_sales_data()
        elif choice == 2:
            a.add_sales_data()
        elif choice == 3:
            a.update_sales_data()
        elif choice == 4:
            a.delete_sales_data()
        elif choice == 5:
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
    