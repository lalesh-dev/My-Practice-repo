class Student:
    name=""
    rollNo=0
    def __init__(self,name,rollNo):
        self.name=name
        self.rollNo=rollNo
 
    def printStudentInfo(self):
        finalStr=f"{self.name}, {self.rollNo}"
        print(finalStr)
   
    @classmethod
    def createStudent(cls, name, rollNo):
        return cls(name, rollNo)
 
objst1=Student("Nikhil",1111)
objst1.printStudentInfo()
 
objeSt2 =Student("sHIVAM",2222)
objeSt2.printStudentInfo()
 
 
objarti=Student.createStudent("Aarti",4444)
 
objeSt3 =Student("Pawan",3333)
objeSt3.printStudentInfo()
buckAress=[objst1,objeSt2,objeSt3]
 
buckAress[0].rollNo
print(buckAress[0].rollNo+buckAress[1].rollNo)
print(objst1.rollNo+objeSt2.rollNo)