# class student:
#     def __init__(self,id,name,city):
#         self.id = id
#         self.name = name
#         self.city = city
#     def studentinfo(self):

# s1=student(101,"Lalesh","Pune")j
# s2=student(103,"Rajesh","Kolhapur")
# s3=student(105,"Aman","Satara")
# print(s3.city,s1.name,s2.id)

class student:
    name="kl"
    def __init__(self,id,name,city):
        self.id1 = id
        self.name = name
        self.city = city
    # def __init__(self):
    #     print("default constructor")

    def studentinfo(self):
        print(f"ID: {self.id1}, Name: {self.name}, City: {self.city}")

# s = student()
# print(s.name)

s1 = student(101,"Lalesh","Pune")
s2 = student(103,"Rajesh","Kolhapur")
s3 = student(105,"Aman","Satara")

s1.studentinfo()
s2.studentinfo()
s3.studentinfo()