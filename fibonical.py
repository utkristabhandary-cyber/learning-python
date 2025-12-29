num=int(input("Enter a number: "))
n1=0
n2=1
count=0
if num<=0:
    print("Please enter a positive number")
elif num==1:
    print("Fibonacci sequence up to",num,":")
    print(n1)
else:
    print("Fibonacci sequence:")
    while count<num:
        print(n1)
        n3=n1+n2
        n1=n2
        n2=n3
        count=count+1