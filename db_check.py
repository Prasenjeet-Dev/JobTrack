from database import get_connection
connection = get_connection()
print("connection to  MySQL successfully")

with connection.cursor() as cursor: #creates cursor and closes as cursor block finishes
    cursor.execute("SELECT * FROM applications")  #sends sql query
    rows = cursor.fetchall() #retrive all rows
    print("database results:",rows) #displays those rows
    if rows:
        print("first column",rows[0]["company"])

connection.close()