import class_service

options = ["add_class","add_student","get_student","get_class"]
print("Welcome to the student management:")
print(f"Select one option: \n {options}")
selected_option = int(input("select position of the option eg: 0,1,2 "))
print(f"Option selected is: {options[selected_option]}")

match selected_option:
    case 0:
        class_service.add_class()
    

