#compare and find value od a ,b,c in quadratic equation
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: ")) 
c = float(input("Enter coefficient c: "))

discriminant = b**2 - 4*a*c

if discriminant > 0:
    root1 = (-b + discriminant**0.5) / (2*a)
    root2 = (-b - discriminant**0.5) / (2*a)
    print(f"Two real roots: {root1} and {root2}")

elif discriminant == 0:
    root = -b / (2*a)
    print(f"One real root: {root}") 

else:
    real_part = -b / (2*a)
    imaginary_part = (abs(discriminant)**0.5) / (2*a)
    print(f"Two complex roots: {real_part} + {imaginary_part}i and {real_part} - {imaginary_part}i")