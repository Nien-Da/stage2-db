#huynh thinh da1
import sqlite3 as sq

DB_NAME = "student.db"

def create_table():
    con = sq.connect(DB_NAME)
    cursor = con.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        gpa REAL
    )
    """)
    con.commit()
    con.close()

def add_student(name, gpa):
    con = sq.connect(DB_NAME)
    cursor = con.cursor()
    cursor.execute("INSERT INTO students (name, gpa) VALUES (?, ?)", (name, gpa))
    con.commit()
    con.close()

def get_high_gpa(min_gpa=6.5):
    con = sq.connect(DB_NAME)
    cursor = con.cursor()
    cursor.execute("SELECT * FROM students WHERE gpa >= ?", (min_gpa,))
    result = cursor.fetchall()
    con.close()
    return result

# Test
create_table()
add_student("Bao", 6.7)
add_student("Ha", 8.0)
print("Students GPA >= 6.5:", get_high_gpa())