# Create a class Student with:

# attributes: name, marks
# method: display() → prints detail

# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
# s1=student("Lalesh",303)
# s2=student("Amit",980)
# s3=student("Lokesh",789)
# print(s1.name,s2.marks,s3.name)

class student:
    def __init__(self,id,name,marks):
        self.id=id
        self.name=name
        self.marks=marks
s=[
    student(87,"Lalesh",980),
    student(90,"Ram",768),
    student(78,"Amit",876)
]
# s.sort(key=lambda x: x.marks)
min_value = 2**31 - 1 
min = min_value
for student in s:
    if( min > student.marks):
         min = student.marks

print(min)

class car:
    def __init__(self,model,colour):
        self.model=model
        self.colour=colour
c1=car("Tesla","Black")
c2=car("Tata","Gray")
c3=car("Toyota","White")

print(c2.colour)