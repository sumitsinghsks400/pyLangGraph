import os
import sqlite3
from config.settings import DB_NAME

# READ DATABASE NAME
# ==============================================================================



# ==============================================================================
# Fetch Student Record based on Student ID
# ==============================================================================
def find_student(student_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    student = cur.execute(
        "SELECT * FROM students WHERE student_id = ?", (student_id,)
    )
    return student.fetchone()

