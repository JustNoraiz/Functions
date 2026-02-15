def add(p,q):
    return p+q
def subtract(p,q):
    return p-q
def multiply(p,q):
    return p*q
def divide(p,q):
    return p/q
print("Please select the option")
print("a.add")
print("b.subtract")
print("c.multiply")
print("d.divide")
choice=input("Please enter your choice: a, b, c, d,")
n1=int(input("Please enter the first number"))
n2=int(input("Please enter the second number"))
if choice=="a":
    print(add(n1,n2))
elif choice=="b":
    print(subtract(n1,n2))
elif choice=="c":
    print(multiply(n1,n2))
elif choice=="d":
    print(divide(n1,n2))
else:
    print("Invalid input")