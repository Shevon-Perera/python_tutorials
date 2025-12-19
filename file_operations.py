#reading from a file,
with open('Readme.txt', 'r') as file:
    data = file.read()

print(data)

# u can do this as well, bu tht eabove one is easier, and u dont need to close the file
f = open("Readme.txt", "r")  # Open for reading
data = f.readlines()           # Read all lines as list
f.close()                    # Important to close file!

print(data)

'''
read()	Read content
readline()	Read a single line
readlines()	Read all lines as list
'''

# to write to a file ,
with open ('test.txt', 'w') as file:
    file.writelines(["test, this is a test, and this is in a list,", "\n is needed,this is the next line, it is a list "])


with open("test.txt", "a") as f:
    f.write("Appending a new line.\n")


'''
Write mode ('w'): Opens the file for writing.
    If the file already exists, it truncates (clears) the file before writing.

Append mode ('a'): Opens the file for writing, 
    but any new data is added at the end, preserving existing content.
'''

#we can put file not found error with this type of shit
