import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password= 'Nahibataunga@14',
    database="student_db"
)

cursor = conn.cursor()

cursor.execute("select * from students")
#cursor.execute("select * from students where college = 'COEP'")
#cursor.execute("select * from students where branch = 'Computer Engineering'")

rows = cursor.fetchall()

print("ID |  Name |  Branch |  College")
print("-" * 50)
for row in rows:
    print(row)

cursor.close()
conn.close()