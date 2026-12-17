# Program ID: Question 41
# Exercise Type: Candidate Record Management
# Tasks Included:
# - Task 1: Write, read, search, update and delete candidate records through a menu

# Original code starts below

# Program to perform write, read, search, update and delete operations
# on records stored in a binary file named candidates.dat

import pickle
import os

def write_records():
    f = open("candidates.dat", "wb")
    n = int(input("Enter the number of candidates: "))
    for i in range(n):
        print("\nCandidate", i + 1)
        cid = int(input("Enter candidate ID: "))
        name = input("Enter candidate name: ")
        marks = float(input("Enter candidate marks: "))
        record = [cid, name, marks]
        pickle.dump(record, f)
    f.close()
    print("Records written successfully.")

def read_records():
    if not os.path.exists("candidates.dat"):
        print("Error: candidates.dat not found!")
        return
    f = open("candidates.dat", "rb")
    print("\nAll Candidate Records:")
    print("=" * 40)
    count = 0
    try:
        while True:
            record = pickle.load(f)
            count += 1
            print("ID:", record[0], "| Name:", record[1], "| Marks:", record[2])
    except EOFError:
        pass
    f.close()
    print("Total records:", count)

def search_record():
    if not os.path.exists("candidates.dat"):
        print("Error: candidates.dat not found!")
        return
    search_id = int(input("Enter candidate ID to search: "))
    f = open("candidates.dat", "rb")
    found = False
    try:
        while True:
            record = pickle.load(f)
            if record[0] == search_id:
                print("Record found!")
                print("ID:", record[0])
                print("Name:", record[1])
                print("Marks:", record[2])
                found = True
                break
    except EOFError:
        pass
    f.close()
    if not found:
        print("Record with ID", search_id, "not found.")

def update_record():
    if not os.path.exists("candidates.dat"):
        print("Error: candidates.dat not found!")
        return
    update_id = int(input("Enter candidate ID to update: "))
    f = open("candidates.dat", "rb")
    records = []
    found = False
    try:
        while True:
            record = pickle.load(f)
            if record[0] == update_id:
                print("Current record — Name:", record[1], "| Marks:", record[2])
                record[1] = input("Enter new name: ")
                record[2] = float(input("Enter new marks: "))
                found = True
            records.append(record)
    except EOFError:
        pass
    f.close()
    if found:
        f = open("candidates.dat", "wb")
        for rec in records:
            pickle.dump(rec, f)
        f.close()
        print("Record updated successfully.")
    else:
        print("Record with ID", update_id, "not found.")

def delete_record():
    if not os.path.exists("candidates.dat"):
        print("Error: candidates.dat not found!")
        return
    delete_id = int(input("Enter candidate ID to delete: "))
    f = open("candidates.dat", "rb")
    records = []
    found = False
    try:
        while True:
            record = pickle.load(f)
            if record[0] == delete_id:
                found = True
                print("Record with ID", delete_id, "deleted.")
            else:
                records.append(record)
    except EOFError:
        pass
    f.close()
    if found:
        f = open("candidates.dat", "wb")
        for rec in records:
            pickle.dump(rec, f)
        f.close()
    else:
        print("Record with ID", delete_id, "not found.")

# Main menu
while True:
    print("\n--- Candidates Record Management ---")
    print("1. Write Records")
    print("2. Read Records")
    print("3. Search Record")
    print("4. Update Record")
    print("5. Delete Record")
    print("6. Exit")

    choice = int(input("Enter your choice (1-6): "))

    if choice == 1:
        write_records()
    elif choice == 2:
        read_records()
    elif choice == 3:
        search_record()
    elif choice == 4:
        update_record()
    elif choice == 5:
        delete_record()
    elif choice == 6:
        print("Exiting program.")
        break
    else:
        print("Invalid choice! Please try again.")
