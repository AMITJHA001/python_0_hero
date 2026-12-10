from pathlib import Path

def read_file():
    with open('./class_db.json','r') as f:
            try:
               yield next(f.readline())
            except Exception as  e:
                print(e)
    


def find_class():
     read_file()
     
    #  for record in read_file:
    #       print(record)
    
    

def add_student():
    class_name = input("Enter class name: ")
    find_class()
   


if __name__ == "main":
    add_student()

    # division = input("Enter division: ")

    
    # student_name = input("Enter Student name: ")

    # db_path = Path('./student.json')
    # if not db_path.exists():
    #     print("Created student db:")
    #     Path.touch("student_db.json")
        
    # with open("student_db.json", "a") as file:
    #     file.write(f"{{\"Student Name\": \"{student_name}\",\"Class Name\": \"{class_name}\", \"Division\": \"{division}\"}}\n")