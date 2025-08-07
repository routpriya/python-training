from flask import Flask,jsonify,request,render_template
from flask_mysqldb import MySQL
app=Flask(__name__)

app.config['MYSQL_HOST']='localhost'
app.config['MYSQL_USER']='root'
app.config['MYSQL_PASSWORD']='roottoor'
app.config['MYSQL_DB']='lax_cse'
mysql=MySQL(app)


@app.route('/')
def hello_world():

    return'Hello World'
    app.run()

@app.route('/myname/<name>')
def print (name):
    return jsonify ({"name":name,"city":"bangalore"}) 

@app.route('/myhtml')
def myhtml():
    return render_template("home.html")


@app.route('/register_save',methods=["GET","post"])
def register_save():
    if request.method=="GET":
        return render_template("register.html")
    else:
        id=request.form.get("id")
        email=request.form.get("email")
        password=request.form.get("password")
        cur=mysql.connection.cursor()
        sql="insert into user(id,email,password) values(%s ,%s,%s)"
        val=[id,email,password]
        cur.execute(sql,val)
        mysql.connection.commit()
        cur.close
        return "registration successful"
        # return f"{email}{password}"

@app.route('/mydetails',methods=["get"])
def mydetails():
    name=request.args.get("name")
    city=request.args.get("city")
    return f"{name} {city}"

@app.route('/getdata')
def getdata():
    id=request.args.get("id")
    sql=""
    if id is None:   
        sql="SELECT * FROM user"  
    else:
        sql=f"SELECT * FROM user where id={id}"
    cur=mysql.connection.cursor()
    cur.execute(sql)
    results=cur.fetchall()
    cur.close()
    return jsonify(results)


@app.route('/getdataInHtml')
def getdataInHtml():
    id=request.args.get("id")
    sql=""
    if id is None:   
        sql="SELECT * FROM user"  
    else:
        sql=f"SELECT * FROM user where id={id}"
    cur=mysql.connection.cursor()
    cur.execute(sql)
    results=cur.fetchall()
    cur.close()
    print("test")
    print(results)
    return render_template("user.html",user=results)


@app.route('/userdetail')
def userDetail():

    id=request.args.get("id")
    sql=f"SELECT * FROM user where id={id}"
    cur=mysql.connection.cursor()
    cur.execute(sql)
    results=cur.fetchall()
    cur.close()
    return render_template("userdetail.html",id=results[0][0],name=results[0][1],email=results[0][2])

    


if __name__=='__main__':
    app.run()






