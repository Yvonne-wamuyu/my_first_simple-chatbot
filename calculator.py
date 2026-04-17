#ask for the user's input

num1=int(input("enter first name:"))
op=input("enter operator:(+,-,*,/,%)")
num2=int(input("enter second name"))

#perform the calculations based on the operator provided by the user

if op == "+":
    print(num1 + num2)

elif op == "-":
    print(num1 - num2)

elif op == "*":
    print(num1 * num2)

elif op == "/":
    print(num1 / num2)

elif op == "%":
    print(num1 % num2)

else:
    print("wrong operator, try again")
 
 