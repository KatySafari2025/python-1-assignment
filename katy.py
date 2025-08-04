num_1=float(input('Enter the first number: '))
num_2=float(input('Enter the second number: '))
arithmetic_operator=input('Enter any arithmetic operator(+, -, *, /): ')

if arithmetic_operator == '+': 
   result = num_1 + num_2
elif arithmetic_operator == '-':
     result = num_1 - num_2
elif arithmetic_operator == '*':
     result = num_1 * num_2
elif arithmetic_operator == '/':
   if num_2 != 0:
      result = num_1 / num_2
   else:
       result = "Error! Division by zero."
else:
    result = "Invalid operation"
if isinstance(result, (int, float)):
    print(f"{num_1} {arithmetic_operator} {num_2} ={result}")
else:
    print(result)

  