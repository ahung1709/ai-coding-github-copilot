print('Hello World!!')

# def sum(a, b):
#     return a + b

# print(sum(1, 2))

# function that takes a list of numbers and returns the sum of the squares of all the numbers
def sum_of_squares(numbers):
    return sum(x**2 for x in numbers) # list comprehension

print(sum_of_squares([1, 2, 3, 4, 5]))


# funktion, die eine Datei als Parameter akzeptiert and den Inhalt der Datei ausgibt
def print_file_content(file_path):
    with open(file_path, 'r') as file:
        content = file.read()
        print(content)

# def my_sum(a, b, c):
#     return a + b + c

def my_sum(numbers: list):
    return sum(numbers)

def print_sum(a, b):
    print(a + b)

def find_roots(a, b, c):
    d = b**2 - 4*a*c
    if d < 0:
        print('No real roots')
    elif d == 0:
        print('One root: ', -b / (2*a))
    else:
        print('Two roots: ', (-b + d**0.5) / (2*a), (-b - d**0.5) / (2*a))
    
find_roots(1, 2, 1)

# ask the user for a number
# print a list of all the divisors of that number
# exclude 1 and the number itself from the list

def divisors():
    num = int(input('Enter a number: '))
    divs = [i for i in range(2, num) if num % i == 0]
    print(divs)

divisors()