from db_config import get_mysql_connection
from tabulate import tabulate


# ================= TABLE FORMAT FUNCTION =================

def print_table(cursor, rows):
    if not rows:
        print("No records found.")
        return

    headers = [desc[0] for desc in cursor.description]
    print(tabulate(rows, headers=headers, tablefmt="grid"))


# ================= MAIN MENU =================

def show_main_menu():
    print("\n===== MySQL Student Management System =====")
    print("1. Insert Data")
    print("2. View Data")
    print("3. Update Data")
    print("4. Delete Data")
    print("5. View Tables")
    print("6. Advanced Queries")
    print("7. Custom SQL Query")
    print("8. Exit")
    return input("Choose an option: ")


# ================= INSERT SECTION =================

def insert_data():
    while True:
        print("\nInsert Into:")
        print("1. Department")
        print("2. Course")
        print("3. Batch")
        print("4. Category")
        print("5. Student")
        print("6. Achievement")
        print("0. Back")

        choice = input("Choose option: ")

        if choice == '0':
            return

        conn = get_mysql_connection()
        cursor = conn.cursor()

        try:
            if choice == '1':
                name = input("Department Name (or 0 to Back): ")
                if name == '0':
                    continue
                cursor.execute("""
                    INSERT INTO student_management_department (name, created_at)
                    VALUES (%s, NOW())
                """, (name,))

            elif choice == '2':
                name = input("Course Name (or 0 to Back): ")
                if name == '0':
                    continue

                cursor.execute("SELECT id, name FROM student_management_department")
                rows = cursor.fetchall()
                print_table(cursor, rows)

                dept_id = input("Department ID (or 0 to Back): ")
                if dept_id == '0':
                    continue

                cursor.execute("""
                    INSERT INTO student_management_course (name, created_at, department_id)
                    VALUES (%s, NOW(), %s)
                """, (name, dept_id))

            elif choice == '3':
                year = input("Batch Year (or 0 to Back): ")
                if year == '0':
                    continue

                cursor.execute("SELECT id, name FROM student_management_course")
                rows = cursor.fetchall()
                print_table(cursor, rows)

                course_id = input("Course ID (or 0 to Back): ")
                if course_id == '0':
                    continue

                cursor.execute("""
                    INSERT INTO student_management_batch (year, created_at, course_id)
                    VALUES (%s, NOW(), %s)
                """, (year, course_id))

            elif choice == '4':
                name = input("Category Name (or 0 to Back): ")
                if name == '0':
                    continue

                cursor.execute("""
                    INSERT INTO student_management_category (name, created_at)
                    VALUES (%s, NOW())
                """, (name,))

            elif choice == '5':
                name = input("Name (or 0 to Back): ")
                if name == '0':
                    continue

                email = input("Email: ")
                reg_no = input("Register Number: ")

                cursor.execute("""
                    SELECT b.id, b.year, c.name AS course, d.name AS department
                    FROM student_management_batch b
                    LEFT JOIN student_management_course c ON b.course_id = c.id
                    LEFT JOIN student_management_department d ON c.department_id = d.id
                """)
                rows = cursor.fetchall()
                print_table(cursor, rows)

                batch_id = input("Batch ID (or 0 to Back): ")
                if batch_id == '0':
                    continue

                status = input("Status (Active/Inactive): ")

                cursor.execute("""
                    INSERT INTO student_management_student
                    (name, email, register_number, status, created_at, batch_id)
                    VALUES (%s, %s, %s, %s, NOW(), %s)
                """, (name, email, reg_no, status, batch_id))

            elif choice == '6':
                cursor.execute("SELECT id, name FROM student_management_student")
                rows = cursor.fetchall()
                print_table(cursor, rows)

                student_id = input("Student ID (or 0 to Back): ")
                if student_id == '0':
                    continue

                title = input("Title: ")
                date = input("Date (YYYY-MM-DD): ")

                cursor.execute("SELECT id, name FROM student_management_category")
                rows = cursor.fetchall()
                print_table(cursor, rows)

                category_id = input("Category ID (or 0 to Back): ")
                if category_id == '0':
                    continue

                cursor.execute("""
                    INSERT INTO student_management_achievement
                    (title, achievement_date, student_id, category_id, created_at)
                    VALUES (%s, %s, %s, %s, NOW())
                """, (title, date, student_id, category_id))

            else:
                print("Invalid choice.")
                continue

            conn.commit()
            print("Inserted successfully.")

        except Exception as e:
            print("Error:", e)

        cursor.close()
        conn.close()


# ================= VIEW SECTION =================

# ================= VIEW SECTION =================

def view_data():
    while True:
        conn = get_mysql_connection()
        cursor = conn.cursor()

        print("\n===== VIEW DATA =====")
        print("1. Students")
        print("2. Departments")
        print("3. Courses")
        print("4. Batches")
        print("5. Categories")
        print("6. Achievements")
        print("0. Back")

        choice = input("Choose option: ")

        if choice == '0':
            cursor.close()
            conn.close()
            return

        try:
            if choice == '1':
                cursor.execute("""
                    SELECT s.id, s.name, s.email, s.status,
                           b.year AS batch,
                           c.name AS course,
                           d.name AS department
                    FROM student_management_student s
                    LEFT JOIN student_management_batch b ON s.batch_id = b.id
                    LEFT JOIN student_management_course c ON b.course_id = c.id
                    LEFT JOIN student_management_department d ON c.department_id = d.id
                """)

            elif choice == '2':
                cursor.execute("SELECT * FROM student_management_department")

            elif choice == '3':
                cursor.execute("""
                    SELECT c.id, c.name, d.name AS department
                    FROM student_management_course c
                    LEFT JOIN student_management_department d
                    ON c.department_id = d.id
                """)

            elif choice == '4':
                cursor.execute("""
                    SELECT b.id, b.year, c.name AS course
                    FROM student_management_batch b
                    LEFT JOIN student_management_course c
                    ON b.course_id = c.id
                """)

            elif choice == '5':
                cursor.execute("SELECT * FROM student_management_category")

            elif choice == '6':
                cursor.execute("""
                    SELECT a.id, a.title, s.name AS student, c.name AS category
                    FROM student_management_achievement a
                    LEFT JOIN student_management_student s
                    ON a.student_id = s.id
                    LEFT JOIN student_management_category c
                    ON a.category_id = c.id
                """)

            else:
                print("Invalid choice.")
                continue

            rows = cursor.fetchall()
            print_table(cursor, rows)

        except Exception as e:
            print("Error:", e)

        input("\nPress Enter to continue...")
        cursor.close()
        conn.close()


# ================= UPDATE SECTION =================

# ================= UPDATE SECTION =================

def update_data():
    while True:
        conn = get_mysql_connection()
        cursor = conn.cursor()

        print("\n===== UPDATE DATA =====")
        print("1. Student")
        print("2. Department")
        print("3. Course")
        print("4. Batch")
        print("5. Category")
        print("6. Achievement")
        print("0. Back")

        choice = input("Choose option: ")

        if choice == '0':
            cursor.close()
            conn.close()
            return

        try:

            # ================= STUDENT =================
            if choice == '1':
                cursor.execute("SELECT id, name FROM student_management_student")
                print_table(cursor, cursor.fetchall())

                sid = input("Enter Student ID to update: ")

                name = input("New Name: ")
                email = input("New Email: ")
                status = input("New Status (active/inactive): ")

                cursor.execute("""
                    UPDATE student_management_student
                    SET name=%s, email=%s, status=%s
                    WHERE id=%s
                """, (name, email, status, sid))


            # ================= DEPARTMENT =================
            elif choice == '2':
                cursor.execute("SELECT id, name FROM student_management_department")
                print_table(cursor, cursor.fetchall())

                did = input("Enter Department ID to update: ")
                name = input("New Department Name: ")

                cursor.execute("""
                    UPDATE student_management_department
                    SET name=%s
                    WHERE id=%s
                """, (name, did))


            # ================= COURSE =================
            elif choice == '3':
                cursor.execute("""
                    SELECT c.id, c.name, d.name AS department
                    FROM student_management_course c
                    LEFT JOIN student_management_department d
                    ON c.department_id = d.id
                """)
                print_table(cursor, cursor.fetchall())

                cid = input("Enter Course ID to update: ")
                name = input("New Course Name: ")

                cursor.execute("""
                    UPDATE student_management_course
                    SET name=%s
                    WHERE id=%s
                """, (name, cid))


            # ================= BATCH =================
            elif choice == '4':
                cursor.execute("""
                    SELECT b.id, b.year, c.name AS course
                    FROM student_management_batch b
                    LEFT JOIN student_management_course c
                    ON b.course_id = c.id
                """)
                print_table(cursor, cursor.fetchall())

                bid = input("Enter Batch ID to update: ")
                year = input("New Year: ")

                cursor.execute("""
                    UPDATE student_management_batch
                    SET year=%s
                    WHERE id=%s
                """, (year, bid))


            # ================= CATEGORY =================
            elif choice == '5':
                cursor.execute("SELECT id, name FROM student_management_category")
                print_table(cursor, cursor.fetchall())

                cat_id = input("Enter Category ID to update: ")
                name = input("New Category Name: ")

                cursor.execute("""
                    UPDATE student_management_category
                    SET name=%s
                    WHERE id=%s
                """, (name, cat_id))


            # ================= ACHIEVEMENT =================
            elif choice == '6':
                cursor.execute("""
                    SELECT id, title FROM student_management_achievement
                """)
                print_table(cursor, cursor.fetchall())

                aid = input("Enter Achievement ID to update: ")
                title = input("New Title: ")

                cursor.execute("""
                    UPDATE student_management_achievement
                    SET title=%s
                    WHERE id=%s
                """, (title, aid))


            else:
                print("Invalid choice.")
                continue

            conn.commit()
            print("Updated successfully.")

        except Exception as e:
            print("Error:", e)

        input("\nPress Enter to continue...")
        cursor.close()
        conn.close()


# ================= DELETE SECTION =================

# ================= DELETE SECTION =================

def delete_data():
    while True:
        conn = get_mysql_connection()
        cursor = conn.cursor()

        print("\n===== DELETE DATA =====")
        print("1. Student")
        print("2. Department")
        print("3. Course")
        print("4. Batch")
        print("5. Category")
        print("6. Achievement")
        print("0. Back")

        choice = input("Choose option: ")

        if choice == '0':
            cursor.close()
            conn.close()
            return

        try:
            if choice == '1':
                cursor.execute("SELECT id, name FROM student_management_student")
                table = "student_management_student"

            elif choice == '2':
                cursor.execute("SELECT id, name FROM student_management_department")
                table = "student_management_department"

            elif choice == '3':
                cursor.execute("SELECT id, name FROM student_management_course")
                table = "student_management_course"

            elif choice == '4':
                cursor.execute("SELECT id, year FROM student_management_batch")
                table = "student_management_batch"

            elif choice == '5':
                cursor.execute("SELECT id, name FROM student_management_category")
                table = "student_management_category"

            elif choice == '6':
                cursor.execute("SELECT id, title FROM student_management_achievement")
                table = "student_management_achievement"

            else:
                print("Invalid choice.")
                continue

            rows = cursor.fetchall()
            print_table(cursor, rows)

            record_id = input("Enter ID to delete (or 0 to Back): ")
            if record_id == '0':
                continue

            cursor.execute(f"DELETE FROM {table} WHERE id=%s", (record_id,))
            conn.commit()
            print("Deleted successfully.")

        except Exception as e:
            print("Error:", e)

        input("\nPress Enter to continue...")
        cursor.close()
        conn.close()


# ================= VIEW TABLES =================

def view_tables():
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute("SHOW TABLES")
    rows = cursor.fetchall()
    print_table(cursor, rows)
    input("\nPress Enter to go back...")
    cursor.close()
    conn.close()


# ================= ADVANCED QUERIES =================

# ================= ADVANCED QUERIES =================

def advanced_queries():
    while True:
        conn = get_mysql_connection()
        cursor = conn.cursor()

        print("\n===== ADVANCED QUERIES MENU =====")
        print("1. Total Students")
        print("2. Active Students")
        print("3. Inactive Students")
        print("4. Students Per Department")
        print("5. Students Per Course")
        print("6. Students With Achievement Count")
        print("7. Students With At Least One Achievement")
        print("8. Students Without Achievements")
        print("9. Top 3 Students By Number Of Achievements")
        print("10. Students and Their Achievement Titles (JOIN)")
        print("11. Students From Same Department (Subquery)")
        print("12. Union of Active and Inactive Students (SET OPERATOR)")
        print("0. Back")

        choice = input("Choose option: ")

        if choice == '0':
            cursor.close()
            conn.close()
            return

        try:

            # 1️⃣ TOTAL STUDENTS
            if choice == '1':
                cursor.execute("SELECT COUNT(*) AS total_students FROM student_management_student")

            # 2️⃣ ACTIVE
            elif choice == '2':
                cursor.execute("""
                    SELECT COUNT(*) AS active_students
                    FROM student_management_student
                    WHERE status='Active'
                """)

            # 3️⃣ INACTIVE
            elif choice == '3':
                cursor.execute("""
                    SELECT COUNT(*) AS inactive_students
                    FROM student_management_student
                    WHERE status='Inactive'
                """)

            # 4️⃣ STUDENTS PER DEPARTMENT
            elif choice == '4':
                cursor.execute("""
                    SELECT d.name AS department, COUNT(s.id) AS total_students
                    FROM student_management_student s
                    LEFT JOIN student_management_batch b ON s.batch_id = b.id
                    LEFT JOIN student_management_course c ON b.course_id = c.id
                    LEFT JOIN student_management_department d ON c.department_id = d.id
                    GROUP BY d.name
                """)

            # 5️⃣ STUDENTS PER COURSE
            elif choice == '5':
                cursor.execute("""
                    SELECT c.name AS course, COUNT(s.id) AS total_students
                    FROM student_management_student s
                    LEFT JOIN student_management_batch b ON s.batch_id = b.id
                    LEFT JOIN student_management_course c ON b.course_id = c.id
                    GROUP BY c.name
                """)

            # 6️⃣ STUDENTS WITH ACHIEVEMENT COUNT
            elif choice == '6':
                cursor.execute("""
                    SELECT s.name, COUNT(a.id) AS achievement_count
                    FROM student_management_student s
                    LEFT JOIN student_management_achievement a
                    ON s.id = a.student_id
                    GROUP BY s.name
                    ORDER BY achievement_count DESC
                """)

            # 7️⃣ STUDENTS WITH AT LEAST ONE ACHIEVEMENT (SUBQUERY)
            elif choice == '7':
                cursor.execute("""
                    SELECT name
                    FROM student_management_student
                    WHERE id IN (
                        SELECT student_id
                        FROM student_management_achievement
                    )
                """)

            # 8️⃣ STUDENTS WITHOUT ACHIEVEMENTS (SUBQUERY)
            elif choice == '8':
                cursor.execute("""
                    SELECT name
                    FROM student_management_student
                    WHERE id NOT IN (
                        SELECT student_id
                        FROM student_management_achievement
                    )
                """)

            # 9️⃣ TOP 3 STUDENTS BY ACHIEVEMENTS
            elif choice == '9':
                cursor.execute("""
                    SELECT s.name, COUNT(a.id) AS achievement_count
                    FROM student_management_student s
                    JOIN student_management_achievement a
                    ON s.id = a.student_id
                    GROUP BY s.name
                    ORDER BY achievement_count DESC
                    LIMIT 3
                """)

            # 🔟 JOIN QUERY
            elif choice == '10':
                cursor.execute("""
                    SELECT s.name AS student,
                           a.title AS achievement,
                           c.name AS category
                    FROM student_management_student s
                    JOIN student_management_achievement a
                    ON s.id = a.student_id
                    LEFT JOIN student_management_category c
                    ON a.category_id = c.id
                """)

            # 1️⃣1️⃣ SUBQUERY EXAMPLE
            elif choice == '11':
                cursor.execute("""
                    SELECT name
                    FROM student_management_student
                    WHERE batch_id IN (
                        SELECT id
                        FROM student_management_batch
                        WHERE course_id IN (
                            SELECT id
                            FROM student_management_course
                        )
                    )
                """)

            # 1️⃣2️⃣ SET OPERATOR (UNION)
            elif choice == '12':
                cursor.execute("""
                    SELECT name, status
                    FROM student_management_student
                    WHERE status='Active'
                    UNION
                    SELECT name, status
                    FROM student_management_student
                    WHERE status='Inactive'
                """)

            else:
                print("Invalid choice.")
                cursor.close()
                conn.close()
                continue

            rows = cursor.fetchall()
            print_table(cursor, rows)

        except Exception as e:
            print("Error:", e)

        input("\nPress Enter to continue...")
        cursor.close()
        conn.close()


# ================= CUSTOM QUERY =================

def custom_query():
    conn = get_mysql_connection()
    cursor = conn.cursor()

    query = input("SQL> (Enter 0 to Back): ")
    if query == '0':
        cursor.close()
        conn.close()
        return

    try:
        cursor.execute(query)

        if query.strip().lower().startswith("select"):
            rows = cursor.fetchall()
            print_table(cursor, rows)
        else:
            conn.commit()
            print("Query executed successfully.")

    except Exception as e:
        print("Error:", e)

    input("\nPress Enter to go back...")
    cursor.close()
    conn.close()


# ================= MAIN LOOP =================

def main():
    while True:
        choice = show_main_menu()

        if choice == '1':
            insert_data()
        elif choice == '2':
            view_data()
        elif choice == '3':
            update_data()
        elif choice == '4':
            delete_data()
        elif choice == '5':
            view_tables()
        elif choice == '6':
            advanced_queries()
        elif choice == '7':
            custom_query()
        elif choice == '8':
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()