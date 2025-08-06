import mysql.connector
def insert(id,name,emai):
    mydb=mysql.connector.connect(
host='localhost',
user='root',
password='roottoor',
database='lax_cse'
        )
    mycursor=mydb.cursor()
    sql="INSERT INTO user(id,name,email) VALUES(%s,%s,%s)"
    val=(id,name,email)
    mycursor.execute(sql,val)
    mydb.commit()
    mycursor.close()
    mydb.close()
    print(mycursor.rowcount,"record inserted")


id=input("enter the id")
name=input("enter the name")
email=input("enter the email")
insert(id,name,email)


