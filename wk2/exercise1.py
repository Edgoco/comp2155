

class Student:
    def __init__(self, fname, lname, studentnum):
        self.fname = fname
        self.lname = lname
        self.studentnum = studentnum

    def __str__(self):
        return f"Student {self.studentnum} {self.fname} {self.lname}"

    def save(self):
        filename = f"{self.studentnum}.txt"
        with open(filename, "w") as fo:
            fo.write(f"{self.fname},{self.lname}")
        return filename

fname = input("Enter first name: ")
lname = input("Enter last name: ")
studentnum = input("Enter student number: ")

student = Student(fname, lname, studentnum)

print(student)

filename = student.save()

with open(filename, "r") as fo:
    data = fo.read().strip().split(",")
    first, last = data[0], data[1]
    print(f"The student first name is: {first}. The student last name is: {last}")