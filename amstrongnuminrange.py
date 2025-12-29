low=int(input("Enter the lower range: "))
high=int(input("Enter the upper range: "))
print(f"Armstrong numbers between {low} and {high} are:")
for num in range(low, high + 1):
    num_str=str(num)
    digits=len(num_str) 
    sum=0
    temp=num
    while temp>0:
        digit=temp%10
        sum=sum + digit**digits
        temp=temp//10   
    if num==sum:
        print(f"{num} ")
