age = 20

if age >= 18:
    print("Adult")
elif age >=50:
    print("old") 
else:
    print("No")


result = "Adult" if age > 18 else "Minor"
print(result)

#swtich


day = 3

match day:

    case 1:
        print("M")
    case 2:
        print("M")
    case _:
        print("Invalid day")