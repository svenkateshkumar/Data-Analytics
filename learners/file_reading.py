
import os
os.remove("file1.txt")

read_file =open("file1.txt","at")
read_file.write("Hello Students from UAE");


payload = b"\x00\x01\x02\x03"

with open("out.bin", "wb") as f:
    f.write(payload)
# "r" - Read - Default value. Opens a file for reading, error if the file does not exist

# "a" - Append - Opens a file for appending, creates the file if it does not exist

# "w" - Write - Opens a file for writing, creates the file if it does not exist

# "x" - Create - Creates the specified file, returns an error if the file exists

# In addition you can specify if the file should be handled as binary or text mode

# "t" - Text - Default value. Text mode

# "b" - Binary - Binary mode (e.g. images)


class MathUtils:
    
    @staticmethod
    def add(a, b):
        return a + b

class MathUtils1:
    def add(a, b):
        return a + b

print(MathUtils1.add(3, 4))

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, data):
        name, age = data.split(",")
        return cls(name, int(age))
p =Person.from_string("John,21")
print(p)