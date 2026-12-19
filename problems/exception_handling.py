# 1. Accept two numbers.
# 2. Return the division result.
# 3. Handle division by zero.
# 4. Handle invalid data types.
# 5. Return meaningful error messages instead of crashing.
# safe_divide(a, b)

class InvalidInputError(Exception):
   pass

def safe_divide(a,b):

    try:
      if not isinstance(a,(int,float)) or not isinstance(b,(int,float)):
           raise InvalidInputError("Input must be number")

      result = a / b

    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except InvalidInputError as e: 
        return f"Invalid Input:{e}"
    except Exception as e:
       return f"Unexpected Error: {e}"
    else:
       return result
    finally:
       print("Division operation completed")

# print(safe_divide(2,3))
# print(safe_divide(10, "2"))
# print(safe_divide(10, 0))
print(safe_divide(10, "abc"))
