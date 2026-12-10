with open('sample.txt','r') as f:

  next(f)  # Skip the first line
  print(f.read())  # Read the rest of the file
   