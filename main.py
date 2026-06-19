import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yash@123",
    database="hospital"
)


cursor = con.cursor()