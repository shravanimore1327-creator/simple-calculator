#Simple Calculator Practice
import math

print("Available operations:")
print("+, -, *, /, %, **")
print("sin, cos, tan, log, exp, sqrt, cbrt, factorial, square, cube")
print("factorial, gcd, lcm, permutations, combinations")

opera = input("Enter operator: ")

# Two-number operations
if opera in ['+', '-', '*', '/', '%', '**', 'gcd', 'lcm', 'permutations', 'combinations']:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if opera == '+':
        print("Addition:", a + b)
    elif opera == '-':
        print("Subtraction:", a - b)
    elif opera == '*':
        print("Multiplication:", a * b)
    elif opera == '/':
        if b != 0:
            print("Division:", a / b)
        else:
            print("Division by zero not allowed")
    elif opera == '%':
        print("Modulus:", a % b)
    elif opera == '**':
        print("Exponentiation:", a ** b)
    elif opera == 'gcd':
        print(math.gcd(a, b))
    elif opera == 'lcm':
        print("LCM:", math.lcm(a, b))
    elif opera == 'permutations':
        print("Permutations:", math.perm(a, b))
    elif opera == 'combinations':
        print("Combinations:", math.comb(a, b))



# Single-number operations
elif opera in ['sin', 'cos', 'tan', 'log', 'exp', 'sqrt', 'factorial','square','cube','cbrt']:
    a = float(input("Enter number: "))

    if opera == 'sin':
        print("Sine:", math.sin(math.radians(a)))
    elif opera == 'cos':
        print("Cosine:", math.cos(math.radians(a)))
    elif opera == 'tan':
        print("Tangent:", math.tan(math.radians(a)))
    elif opera == 'log':
        print("Logarithm:", math.log(a))
    elif opera == 'exp':
        print("Exponential:", math.exp(a))
    elif opera == 'sqrt':
        print("Square root:", math.sqrt(a))
    elif opera == 'factorial':
        print("Factorial:", math.factorial(int(a)))
    elif opera == 'square':
        print("Square:", a ** 2)
    elif opera == 'cube':
        print("Cube:",a ** 3)
    elif opera == 'cbrt':
        print("Cube root:", math.cbrt(a))

else:
    print("Invalid operator")
