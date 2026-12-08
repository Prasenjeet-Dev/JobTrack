import pymysql #makes the mysql driver available
from getpass import getpass #allows us to request password without displaing it 
connection = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password=getpass("MySQL password: "),
    database="jobtrack_db"
) #attempts to connects mysql
print("connection to  MySQL successfully")

with connection.cursor(pymysql.cursors.DictCursor) as cursor: #creates cursor and closes as cursor block finishes
    cursor.execute("SELECT * FROM applications")  #sends sql query
    rows = cursor.fetchall() #retrive all rows
    print("database results:",rows) #displays those rows
    if rows:
        print("first column",rows[1]["company"])

connection.close()