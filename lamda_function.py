import functools
# EXAMPLE 1 
import math
x = lambda n:math.sqrt(n)+n**2
n = float(input("enter your value :"))
print(x(n))

# EXAMPLE 2
add=(lambda a,b:a+b)
a = float(input ("enter your first value :"))
b = float(input("enter your second value :"))
print("addition =",add(a,b))

# EXAMPLE 3
check = lambda x: "even" if x%2==0 else "odd"
x = int(input("CHECK THE NUMBER IS ODD OR EVEN ="))
print(check(x))

# EXAMPLE 4
largest = lambda a,b,c:a if a>b and a>c else b if b>c else c
a = int(input("enter your first value :"))
b = int(input("enter your second  value :"))
c = int(input("enter your third  value :"))
print("largest number is = ",largest(a,b,c))

#EXAMPLE 5
print(lambda a:a.upper(),("sawez"))

#EXAMPLE 6
numbers = [23,53,24,86,32,641,432,53,53]
check_even_odd = lambda n:n%2==0
print(list(filter(check_even_odd,numbers)))

#EXAMPLE 7

marks = [23,45,64,64,24]
total = lambda a,b:a+b
print(functools.reduce(total,marks)/len(marks))
