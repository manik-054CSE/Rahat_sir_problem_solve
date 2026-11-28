total_credit=0
total_point=0
for i in range(1,4):
    credit=float(input("Enter course credit"))
    grade=float(input("Enter grade point"))
    total_credit +=credit
    total_point +=credit*grade
cgpa =total_point/total_credit
print("CGPA =",cgpa)