def add(a,b):

    return a+b

def sub(a,b):

    return a-b

def mul(a,b):

    return a*b

def div(a,b):

    if b==0:
        return "Error: Division by zero"
    else:
        return a/b

def modulus(a,b):

    if b==0:
        return "Error: Modulus by zero"
    else:
        return a%b


print("Enter Your Choice:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Modulus (%)")
print("6. Exist")


while True:
    c=int(input("Enter Choice [1-6]: "))

    if c==6:
        print("Thank You! Calculator Existed")
        break
    if c not in [1,2,3,4,5]:
        print("Invalid Choice")
        continue
    try:
        a=float(input("Enter First Value: "))
        b=float(input("Enter Second Value: "))
    except ValueError:
        print("Invalid Input. Please enter only the float values")
        continue

    if c==1:
        print("Addition: ",add(a,b))

    elif c==2:
        print("Subtraction: ",sub(a,b))

    elif c==3:
        print("Multiplication: ",mul(a,b))

    elif c==4:
        print("Division: ",div(a,b))

    elif c==5:
        print("Reminder: ",modulus(a,b))

    else:
        print("Invalid Choice")







