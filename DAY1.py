#student Grade Calculator

class Student:

    def __init__(self,Mark):
        self.Mark=Mark
        self.n=len(Mark)

    def total(self):
        return sum(self.Mark)

    def average(self):
        return self.total()/self.n
    
    def grade(self):
        avg=self.average()
 
        if avg>=90:
            return "Outstanding!, The Grade is 'A+' " 
        
        elif avg>=80:
            return "Very Good!, The Grade is 'A'"
   
        elif avg>=70:
            return "Good!,The Grade is 'B'"

        elif avg>=60:
            return "Word Hard!, The Grade is 'C'"

        else:
            return "Failed!, The Grade is 'F' "
           
n= int(input("Enter Number Of Subjects: "))
Mark=[]
for _ in range(1,n+1):
    m=int(input(f"Enter Your Mark {_}: "))
    Mark.append(m)
# m2=int(input("Enter Your Mark2:  "))
# m3=int(input("enter your Mark3: "))
print("-----------------------------") 

s=Student(Mark)
print("STUDENT GRADE CALCULATOR ")
print("-------------------------")
print("TOTAL :",s.total())
print("AVERAGE: ",s.average())
print("GRADE: ",s.grade())
