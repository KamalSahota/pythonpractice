number_of_students=int(input("Please Enter the number of students: "))
student_name=[]
student_score=[]
passed=[]
failed=[]

for i in range (number_of_students):
	name=input("Please enter the students name: ")
	score=input("Please enter the students Scores: ")
	student_name.append(name)
	student_score.append(score)

for x in range (student_score):
		if(x>=70):
			passed.append(x)
		else:
			failed.append(x)

for z in passed:
	print(student_name)
	print(student_score)

for h in failed:
	print(student_name)
	print(student_score)


			