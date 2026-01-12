a = int(input('enter your first number:'))
b = int(input('enter your second number:'))
        
op = input("enter operation (+, -, *, /): ")

if op == '+':
   print(a+b)
elif op == '-':
   print(a-b)
elif op == '*':
   print(a*b)
elif op == '/':
   print(a/b)

else:
   print("invalid")