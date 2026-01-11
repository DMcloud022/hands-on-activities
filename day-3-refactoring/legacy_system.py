import json
import os
import time
import random

data_store = []

def load_data():
    global data_store
    if os.path.exists("storage.json"):
        f = open("storage.json", "r")
        content = f.read()
        f.close()
        if content:
            data_store = json.loads(content)
    else:
        data_store = []

def save_data():
    f = open("storage.json", "w")
    f.write(json.dumps(data_store))
    f.close()

def add_record(name, age, email):
    if not name or not email:
        print("Name and email are required")
        return
    if age < 0 or age > 150:
        print("Invalid age")
        return
    
    id = random.randint(1000, 9999)
    record = {"id": id, "name": name, "age": age, "email": email, "created": time.time()}
    data_store.append(record)
    save_data()
    print("Record added successfully")

def find_record(id):
    for record in data_store:
        if record["id"] == id:
            return record
    return None

def delete_record(id):
    global data_store
    for i in range(len(data_store)):
        if data_store[i]["id"] == id:
            del data_store[i]
            save_data()
            print("Record deleted")
            return
    print("Record not found")

def update_record(id, name, age, email):
    record = find_record(id)
    if record:
        if name:
            record["name"] = name
        if age and age > 0 and age < 150:
            record["age"] = age
        if email:
            record["email"] = email
        save_data()
        print("Record updated")
    else:
        print("Record not found")

def list_all_records():
    if len(data_store) == 0:
        print("No records found")
        return
    
    print("All Records:")
    for record in data_store:
        created_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(record["created"]))
        print(f"ID: {record['id']}, Name: {record['name']}, Age: {record['age']}, Email: {record['email']}, Created: {created_time}")

def search_records(term):
    results = []
    for record in data_store:
        if term.lower() in record["name"].lower() or term.lower() in record["email"].lower():
            results.append(record)
    
    if len(results) == 0:
        print("No matching records found")
    else:
        print(f"Found {len(results)} matching records:")
        for record in results:
            print(f"ID: {record['id']}, Name: {record['name']}, Age: {record['age']}, Email: {record['email']}")

def get_statistics():
    if len(data_store) == 0:
        print("No data available for statistics")
        return
    
    total_records = len(data_store)
    ages = []
    for record in data_store:
        ages.append(record["age"])
    
    avg_age = sum(ages) / len(ages)
    min_age = min(ages)
    max_age = max(ages)
    
    print(f"Statistics:")
    print(f"Total Records: {total_records}")
    print(f"Average Age: {avg_age:.1f}")
    print(f"Youngest: {min_age}")
    print(f"Oldest: {max_age}")

def main_menu():
    while True:
        print("\n=== Record Management System ===")
        print("1. Add Record")
        print("2. View All Records")
        print("3. Find Record by ID")
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Search Records")
        print("7. Show Statistics")
        print("8. Exit")
        
        choice = input("Enter your choice (1-8): ")
        
        if choice == "1":
            name = input("Enter name: ")
            try:
                age = int(input("Enter age: "))
            except:
                print("Invalid age format")
                continue
            email = input("Enter email: ")
            add_record(name, age, email)
        
        elif choice == "2":
            list_all_records()
        
        elif choice == "3":
            try:
                id = int(input("Enter record ID: "))
            except:
                print("Invalid ID format")
                continue
            record = find_record(id)
            if record:
                print(f"Found: ID: {record['id']}, Name: {record['name']}, Age: {record['age']}, Email: {record['email']}")
            else:
                print("Record not found")
        
        elif choice == "4":
            try:
                id = int(input("Enter record ID to update: "))
            except:
                print("Invalid ID format")
                continue
            name = input("Enter new name (leave blank to keep current): ")
            age_str = input("Enter new age (leave blank to keep current): ")
            age = None
            if age_str:
                try:
                    age = int(age_str)
                except:
                    print("Invalid age format")
                    continue
            email = input("Enter new email (leave blank to keep current): ")
            update_record(id, name if name else None, age, email if email else None)
        
        elif choice == "5":
            try:
                id = int(input("Enter record ID to delete: "))
            except:
                print("Invalid ID format")
                continue
            delete_record(id)
        
        elif choice == "6":
            term = input("Enter search term: ")
            search_records(term)
        
        elif choice == "7":
            get_statistics()
        
        elif choice == "8":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    load_data()
    main_menu()