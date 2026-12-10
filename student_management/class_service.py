from pathlib import Path
def add_class():
    class_name = input("Enter class name: ")
    division = input("Enter division: ")
    db_path = Path('./class_db.json')
    if not db_path.exists():
        print("Created class db:")
        Path.touch("class_db.json")
        
    with open("class_db.json", "a") as file:
        file.write(f"{{\"Class Name\": \"{class_name}\", \"Division\": \"{division}\"}}\n")


