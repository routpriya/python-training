import mysql.connector
def check_email_exists(input_email):

    mydb=mysql.connector.connect(
    host='localhost',
    user='root',
    password='roottoor',
    database='lax_cse'
            )
    mycursor=mydb.cursor()
    mycursor.execute("SELECT count(id) as count FROM user where email=%s",[input_email])
    myresult=mycursor.fetchall()
    print(result)
    if myresult[0][0]>=1:
        print("email already exists")
    else:
        print:("email doesnot exist")
    mycursor.close()
    mydb.close()
input_email=input("enter the email to check")
check_email_exists(input_email)
    