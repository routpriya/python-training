def insertData():
    mydb=mysql.connector.connect(
    host='localhost',
    user='root',
    password='roottoor',
    database='lax_cse'
    mycursor=mydb.cursor()
    sql="INSERT INTO user(id,name,email) VALUES(%s,%s,%s)"
    val=(id,name,email)
    mycursor.execute(sql,val)
    mydb.commit()
    mycursor.close()
    mydb.close()
    print("data inserted")

# def updateData():
# mydb=mysql.connector.connect(
#     host='localhost',
#     user='root',
#     password='roottoor',
#     database='lax_cse'
#     mycursor=mydb.cursor()
#     sql="UPDATE ser WHERE id=9"
#     val=(id)
#     mycursor.execute(sql,val)
#     mydb.commit()
#     mycursor.close()
#     mydb.close()
#     print("data deleted")

    
# def deleteData():
#     mydb=mysql.connector.connect(
#     host='localhost',
#     user='root',
#     password='roottoor',
#     database='lax_cse'
#     mycursor=mydb.cursor()
#     sql="DELETE FROM user WHERE id=9"
#     val=(id)
#     mycursor.execute(sql,val)
#     mydb.commit()
#     mycursor.close()
#     mydb.close()
#     print("data deleted")


# def selectData():
