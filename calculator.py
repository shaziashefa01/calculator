def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Zero diye bhag kora jay na"
    return a / b

print("Simple Calculator")
print("1. Jog (+)")
print("2. Biyog (-)")
print("3. Gun (*)")
print("4. Bhag (/)")

choice = input("Choice dao (1/2/3/4): ")
num1 = float(input("Prothom number: "))
num2 = float(input("Ditiyo number: "))

if choice == "1":
    print("Result:", add(num1, num2))
elif choice == "2":
    print("Result:", subtract(num1, num2))
elif choice == "3":
    print("Result:", multiply(num1, num2))
elif choice == "4":
    print("Result:", divide(num1, num2))
else:
    print("Bhul choice")
