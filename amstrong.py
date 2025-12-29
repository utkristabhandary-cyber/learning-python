num=int(input("Enter a number: "))
num_str=str(num)
digits=len(num_str) 
sum=0
temp=num
while temp>0:
    digit=temp%10
    sum=sum + digit**digits
    temp=temp//10   
if num==sum:
        print(f"{num} is an Armstrong number")
else:
        print(f"{num} is not an Armstrong number")