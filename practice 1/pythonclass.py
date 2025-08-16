class Students:
    def __init__(self,num):
        self.numofstudents=num
        self.studentfname=[]
        self.studentlname=[]

    def Studentsname(self):
        for i in range(0,self.numofstudents,1):
            self.fname=input('Please Enter Students First Name: ')
            self.studentfname.append(self.fname)
            self.lname=input('Please Enter Students Last Name: ')
            self.studentlname.append(self.lname)
            
    
    def Printstud(self):
        for i in range(0,self.numofstudents,1):
            self.f=self.studentfname[i]
            self.l=self.studentlname[i]
            print("Student First Name is: ", self.f)
            print("Student Last name is: ",self.l)

 
   
numofstudents=int(input('Please Enter Number of Students: '))
num=Students(numofstudents)
num.Studentsname()
num.Printstud()

