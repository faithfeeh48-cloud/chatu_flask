#import flask
from flask import *
#importing pymysql
import pymysql

#initializing the flask app
app = Flask (__name__)

import os
app.config['APLOAD_FOLDER'] ='static/images'


#creating route that corresponds to the web application function
@app.route("/api/signup", methods = ["POST"])
#corresponding web application function
def signup():
    #get user input from user request
    username = request.form['username']
    password = request.form['password']
    email = request.form ['email']
    phone= request.form['phone']


    #creating a connection to the database
    connection = pymysql.connect(host = 'localhost',user = 'root',password='',database='chatusokogarden')
    #defimimg th cursor
    cursor = connection.cursor()
    #defining the sql to insert data
    sql = "insert into users (username, password, email, phone) values(%s, %s, %s, %s )"
    #define our data that will replace the placeholders in sql
    data = (username,password,email,phone)
    #execute the query
    cursor.execute(sql, data)
    # we need to commit to sav the changes in the database
    connection.commit()
    #return the message to the user to show signup was successful
    return jsonify({"success" : "thank you for signing up"})

#importing Dictcursor
import pymysql.cursors

#creating the route
@app.route("/api/signin",methods = ['POST'])
#defining the corresponding function
def signin():
    #get user inputs
    email = request.form ['email']
    password = request.form ['password']
    #creat a connection tothe database
    connection = pymysql.connect (host='localhost',user = 'root',password ='', database ='chatusokogarden')
    #define the cusor
    cursor = connection.cursor (pymysql.cursors.DictCursor)
    #defining the sql query to select 
    sql = "select * from users where  email = %sand password =%s"
    #definin /preparing data to the placeholders
    data = (email, password)
    #execute the query
    cursor.execute(sql,data)
    #creating conditions for whenthe sql returns to zero and more rows
    count = cursor.rowcount
    #conditio for when row are zero
    if count == 0:
       return jsonify({"message": "login failed"})
    else:
       #tells cursor to pick the first row
       user = cursor.fetchone()
       return jsonify ({"message":"login successful" ,"user": user})




#add_product API
#creating the route 
@app.route("/api/add_products",methods = ['POST'])
#defining the corresponding wed applicatin function
def add_product():
    #get user inputs
    product_name=request.form['product_name']
    product_description=request.form['product_description']
    product_cost=request.form['product_cost']
    photo=request.files['product_photo']

    #get the image filename
    filename = photo.filename
    #specify where the image will be stored
    photo_path = os.path.join(app.config['APLOAD_FOLDER'],filename)
    #saving a photo
    photo.save(photo_path)


    #connecting to the database
    connection=pymysql.connect(user= 'root',host= 'localhost',password='',database='chatusokogarden')
    #defining the cusor
    cursor=connection.cursor()
    #creat the sql query
    sql ="insert into product_details(product_name,product_description,product_cost,product_photo) value(%s,%s,%s,%s)"
    #preparing the data
    data = (product_name,product_description,product_cost,filename)
    #execute the query
    cursor.execute(sql,data)
    #commit/save changes to the database
    connection.commit()
    #return a response
    return jsonify({"message":"product details added successfully"})

#get_product_details api
#creating the route
@app.route("/api/get_product_details")
#define the corresponding function
def get_product_details():
    #establishing the connection to the database
    connection = pymysql.connect( host='localhost',user='root',password='',database='chatusokogarden')
    #define the cursor
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    #defining the sql query
    sql='select*from product_details'
    #executing the sql query
    cursor.execute(sql)
    #fetching all the rows returned after sql execution
    product_details =cursor.fetchall()
    #closing the database connection
    connection.close()
    #returning a response tu the user
    return jsonify(product_details)






#run the app
app.run(debug = True)
