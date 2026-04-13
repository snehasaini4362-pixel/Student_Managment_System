import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from databasee.connection import create_connection
from modelss.student import student

class services:
    def  create_table(self):
        conn=create_connection()
        # cursor-> pointer which is used too move into the database which is used to execute the sql queries 
        cursor = conn.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS student(id Integer Primary key Autoincrement,
                        name TEXT,
                        age INTEGER,
                        course TEXT,
                        email TEXT)
                        """)
        conn.commit()
        conn.close() 

        # insert one student into the table
    def add_student(self,student):
        conn=create_connection()
        cursor=conn.cursor()
        cursor.execute("INSERT INTO student (name,age,course,email)values(?,?,?,?)",
                    ( student.name,student.age,student.course,student.email) )
        conn.commit()
        conn.close()   
    # update student  detail
    def update_deatil(self,id,student):
        conn=create_connection()
        cur=conn.cursor()
        cur.execute()   

    def view_student(self):
        conn=create_connection()
        cur=conn.cursor()
        cur.execute("SELECT * FROM student")
        data=cur.fetchall()
        return data     

    def delete_table(self):
        conn=create_connection()
        cur=conn.cursor()
        cur.execute("DROP TABLE IF EXISTS student")
        conn.commit()
        conn.close()    

if __name__=='__main__':
    obj=services()
    obj.create_table()
    print('student table created successfully!')
    s=student(1,"sneha",24,'data engineering',"snehasaini2@gmail.com")
    obj.add_student(s)
    print("student details added successfully!")
    data= obj.view_student()
    print("the data is:")
    print(data)
    data1=obj.delete_table()
    print("the data is delete:")
    print(data1)



