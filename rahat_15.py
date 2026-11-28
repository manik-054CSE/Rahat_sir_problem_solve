a=int(input("Enter a number:"))
b=int(input("Enter b number:"))
if b!=0:
    if a%b==0:
        print("Divisible")
    else:
        print("Not Divisiable")
else:
    print("Division by Zero npt possible")