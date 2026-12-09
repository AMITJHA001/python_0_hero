# firstname = "Amit"
# lastname = "Jha"
# message = "my name is  %s %s" %(firstname, lastname)

# message = "my name is {} {}".format(firstname,lastname)
# print(message)

# message = "my name is {1} {0}".format(firstname,lastname)
# print(message)

# message = "my name is {firstname} {lastname}".format(firstname = firstname,lastname = lastname)
# print(message)


fullname = {"firstname":"Amit","lastname":"Jha"}
message = "my name is {firstname} {lastname}".format(**fullname)

print(message)