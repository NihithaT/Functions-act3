def add(x,y):
    return x+y

def sub(x,y):
    return x-y

def mul(x,y):
    return x*y

def div(x,y):
    return x//y

print("Welcome to Calculator App...")
print("Enter your choice ")
print("1.ADD")
print("2.SUB")
print("3.MUL")
print("4.DIV")

num1 = int(input("\nEnter first number : "))
num2 = int(input("\nEnter second number : "))

choice = int(input("Enter your choice : "))

if choice == 1:
    print(add(num1, num2))

elif choice == 2:
    print(sub(num1, num2))

elif choice == 3:
    print(mul(num1, num2))

elif choice == 4:
    print(div(num1, num2))

else:
    print("Invalid input")