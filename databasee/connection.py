import sqlite3
def create_connection():
    return sqlite3.connect('student.dbb')

if __name__== '__main__':
    create_connection()
    print("database created succesfully!")