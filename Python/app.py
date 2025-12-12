# app.py
from db_connection import get_connection, init_db
from pathlib import Path

def show_all_results():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    SELECT s.roll_no, s.name,
           SUM(m.marks_obtained) AS total_marks,
           SUM(m.max_marks) AS max_total,
           ROUND( (SUM(m.marks_obtained)*100.0) / SUM(m.max_marks), 2) AS percentage
    FROM students s
    JOIN marks m ON s.student_id = m.student_id
    GROUP BY s.student_id
    ORDER BY percentage DESC;
    """)
    rows = cur.fetchall()
    print("\n-- Student Results --")
    for r in rows:
        print(f"{r['roll_no']} | {r['name']} | {r['total_marks']}/{r['max_total']} | {r['percentage']}%")
    conn.close()

def student_report(roll_no):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    SELECT s.name, subj.subject_name, m.marks_obtained, m.max_marks
    FROM students s
    JOIN marks m ON s.student_id = m.student_id
    JOIN subjects subj ON subj.subject_id = m.subject_id
    WHERE s.roll_no = ?
    """, (roll_no,))
    rows = cur.fetchall()
    if not rows:
        print("No records found for", roll_no)
    else:
        print(f"\nReport for {rows[0]['name']} ({roll_no})")
        for r in rows:
            print(f"{r['subject_name']}: {r['marks_obtained']}/{r['max_marks']}")
    conn.close()

def main():
    # initialize DB if not exists
    from db_connection import DB_PATH
    if not DB_PATH.exists():
        init_db()

    while True:
        print("\n1) Show all results\n2) Student report by roll\n3) Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_all_results()
        elif ch == "2":
            rn = input("Enter roll_no (e.g. R001): ").strip()
            student_report(rn)
        elif ch == "3":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
