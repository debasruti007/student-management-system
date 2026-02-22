import mysql.connector

def get_mysql_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",             
        password="DimpyGope@1", 
        database="student_management_db"
    )
