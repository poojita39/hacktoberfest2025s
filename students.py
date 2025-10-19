import sqlite3

con = sqlite3.connect("students.db")
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS student(id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)")
cur.execute("INSERT INTO student(name, marks) VALUES('Asha', 92)")
cur.execute("INSERT INTO student(name, marks) VALUES('Ravi', 85)")
con.commit()
for row in cur.execute("SELECT * FROM student"):
    print(row)
con.close()
