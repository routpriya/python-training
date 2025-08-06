# import sqlite3
# com=sqlite3.connect('mydata.db')
# cursor=conn.cursor()
# cursor.execute('''
# CREATE TABLE IF NOT EXSISTS users(
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     age INTEGER

# ) 
# ''')
# comm.close()
try:
    x = int(input("Enter a number: "))
    result = 10 / x
except ZeroDivisionError:
    print("You cannot divide by zero.")
except ValueError:
    print("Invalid input. Please enter a valid number.")
except Exception as e:
    print(f"An error occurred: {e}")