from database import get_connection

connection = get_connection()

try:
    print("Connected to MySQL successfully")

    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM applications")
        rows = cursor.fetchall()

        print("Database results:", rows)

        if rows:
            print("First company:", rows[0]["company"])

finally:
    connection.close()