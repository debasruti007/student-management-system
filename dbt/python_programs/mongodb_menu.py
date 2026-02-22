from mongo_config import get_mongo_collection
from tabulate import tabulate
from bson.objectid import ObjectId
import json

# -------------------- Utility Table Function --------------------

def print_table(data, headers):
    if not data:
        print("No records found.")
        return
    print(tabulate(data, headers=headers, tablefmt="grid"))

# -------------------- Predefined Options --------------------

DEPARTMENTS = ["Science", "Arts", "Commerce", "Management", "Law"]
COURSES = ["B.Sc. Statistics", "M.Sc. DS", "BCA", "MBA"]
BATCHES = ["2021-2025", "2022-2026", "2023-2027"]

# -------------------- Insert Student --------------------

def insert_student():
    collection = get_mongo_collection()

    name = input("Name: ")
    email = input("Email: ")
    reg_no = input("Register Number: ")
    status = input("Status (Active/Inactive): ")

    # ---------------- Department Selection ----------------
    while True:
        print("\nAvailable Departments:")
        for i, d in enumerate(DEPARTMENTS, 1):
            print(f"{i}. {d}")
        print("0. Add New Department")

        dept_choice = input("Choose option: ")

        if dept_choice == "0":
            new_dept = input("Enter New Department: ")
            DEPARTMENTS.append(new_dept)
            dept = new_dept
            break
        elif dept_choice.isdigit() and 1 <= int(dept_choice) <= len(DEPARTMENTS):
            dept = DEPARTMENTS[int(dept_choice) - 1]
            break
        else:
            print("Invalid choice. Try again.")

    # ---------------- Course Selection ----------------
    while True:
        print("\nAvailable Courses:")
        for i, c in enumerate(COURSES, 1):
            print(f"{i}. {c}")
        print("0. Add New Course")

        course_choice = input("Choose option: ")

        if course_choice == "0":
            new_course = input("Enter New Course: ")
            COURSES.append(new_course)
            course = new_course
            break
        elif course_choice.isdigit() and 1 <= int(course_choice) <= len(COURSES):
            course = COURSES[int(course_choice) - 1]
            break
        else:
            print("Invalid choice. Try again.")

    # ---------------- Batch Selection ----------------
    while True:
        print("\nAvailable Batches:")
        for i, b in enumerate(BATCHES, 1):
            print(f"{i}. {b}")
        print("0. Add New Batch")

        batch_choice = input("Choose option: ")

        if batch_choice == "0":
            new_batch = input("Enter New Batch (e.g., 2025-2027): ")
            BATCHES.append(new_batch)
            batch = new_batch
            break
        elif batch_choice.isdigit() and 1 <= int(batch_choice) <= len(BATCHES):
            batch = BATCHES[int(batch_choice) - 1]
            break
        else:
            print("Invalid choice. Try again.")

    # ---------------- Achievements ----------------
    achievements = []
    add_ach = input("Add achievement? (yes/no): ").lower()
    while add_ach == "yes":
        title = input("Achievement Title: ")
        category = input("Category: ")
        achievements.append({
            "title": title,
            "category": category
        })
        add_ach = input("Add another achievement? (yes/no): ").lower()

    student_doc = {
        "name": name,
        "email": email,
        "register_number": reg_no,
        "status": status,
        "department": dept,
        "course": course,
        "batch": batch,
        "achievements": achievements
    }

    collection.insert_one(student_doc)
    print("Student inserted successfully.")

# -------------------- View Students --------------------

def view_students():
    collection = get_mongo_collection()
    students = list(collection.find())

    table_data = []

    for s in students:
        achievements = ", ".join([a["title"] for a in s.get("achievements", [])])
        table_data.append([
            str(s["_id"]),
            s.get("name"),
            s.get("email"),
            s.get("department"),
            s.get("course"),
            s.get("batch"),
            s.get("status"),
            achievements
        ])

    headers = ["ID", "Name", "Email", "Department", "Course", "Batch", "Status", "Achievements"]
    print_table(table_data, headers)

# -------------------- Update Student --------------------

def update_student():
    collection = get_mongo_collection()
    view_students()
    student_id = input("Enter Student ID to update: ")

    print("1. Update Name")
    print("2. Update Email")
    print("3. Update Status")
    print("4. Add Achievement")
    choice = input("Choice: ")

    if choice == "1":
        new_value = input("New Name: ")
        collection.update_one({"_id": ObjectId(student_id)}, {"$set": {"name": new_value}})
    elif choice == "2":
        new_value = input("New Email: ")
        collection.update_one({"_id": ObjectId(student_id)}, {"$set": {"email": new_value}})
    elif choice == "3":
        new_value = input("New Status: ")
        collection.update_one({"_id": ObjectId(student_id)}, {"$set": {"status": new_value}})
    elif choice == "4":
        title = input("Achievement Title: ")
        category = input("Category: ")
        collection.update_one(
            {"_id": ObjectId(student_id)},
            {"$push": {"achievements": {"title": title, "category": category}}}
        )
    else:
        print("Invalid choice")
        return

    print("Student updated successfully.")

# -------------------- Delete Student --------------------

def delete_student():
    collection = get_mongo_collection()
    view_students()
    student_id = input("Enter Student ID to delete: ")
    collection.delete_one({"_id": ObjectId(student_id)})
    print("Student deleted successfully.")

# -------------------- Aggregation (Structured Group By) --------------------

def aggregation_menu():
    collection = get_mongo_collection()

    print("\n1. Group by Department")
    print("2. Group by Course")
    print("3. Group by Status")
    choice = input("Choice: ")

    field_map = {
        "1": "department",
        "2": "course",
        "3": "status"
    }

    if choice not in field_map:
        print("Invalid choice")
        return

    result = collection.aggregate([
        {"$group": {"_id": f"${field_map[choice]}", "count": {"$sum": 1}}}
    ])

    table_data = []
    for r in result:
        table_data.append([r["_id"], r["count"]])

    headers = ["Category", "Student Count"]
    print_table(table_data, headers)

# -------------------- Filter Queries --------------------

def filter_students():
    collection = get_mongo_collection()

    print("\n1. Active Students")
    print("2. Inactive Students")
    choice = input("Choice: ")

    status = "Active" if choice == "1" else "Inactive"
    students = list(collection.find({"status": status}))

    table_data = []
    for s in students:
        table_data.append([s.get("name"), s.get("email"), s.get("department"), s.get("status")])

    headers = ["Name", "Email", "Department", "Status"]
    print_table(table_data, headers)

# -------------------- Custom Query --------------------

def custom_query():
    collection = get_mongo_collection()
    print("Enter MongoDB filter as JSON (Example: {\"status\":\"Active\"})")
    try:
        query = json.loads(input("Query: "))
        results = list(collection.find(query))

        table_data = []
        for r in results:
            table_data.append([str(r["_id"]), r.get("name"), r.get("email"), r.get("department")])

        headers = ["ID", "Name", "Email", "Department"]
        print_table(table_data, headers)

    except:
        print("Invalid JSON format.")

# -------------------- Main Menu --------------------

def main():
    while True:
        print("\n--- MongoDB Student Management Menu ---")
        print("1. Insert Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Aggregation (Group By)")
        print("6. Filter Queries")
        print("7. Custom Query")
        print("8. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            insert_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            aggregation_menu()
        elif choice == "6":
            filter_students()
        elif choice == "7":
            custom_query()
        elif choice == "8":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()