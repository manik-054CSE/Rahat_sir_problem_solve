n=int(input("Enter a number:"))
if n>=1:
    for i in range(2,n):
        if n%i ==0:
            print("not prime number")
            
        else:
            print("Prime numer")
            break
else:
    print("Not prime number")           