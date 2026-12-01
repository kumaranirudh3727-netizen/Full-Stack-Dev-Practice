#  1  arithmetic operator :- +, -, *, /, %, **
# It is used to perform some operations between two operands(variables)

a = 10
b = 20

c = a + b
d = a - b
e = a * b
f = a / b
g = a % b
h = a ** b

print(c)
print(d)
print(e)
print(f)
print(g)
print(h)

# 2 assignment operator :- =, +=, -=, *=, /=, %=, **=
# It Assign the value after performing the opration 

print(a)
 
a +=5
print(a)

a -=3
print(a)

a *=4
print(a)

a /=2
print(a)

a //= 2
print(a)

a %= 3
print(a) 

a **= 2
print(a)


# 3 logical operator :- and, or, not
a = 10
b = 5

# AND Operator
print(a > 5 and b < 10)


# OR Operator
print(a > 15 or b < 10)


# NOT Operator
print(not(a > 5))       

# 4 membership operator :- in, not in                           
# It provide value Boolien ans true and false

fruits = ["Apple", "Banana", "Mango"]

print("Apple" in fruits)
print("Orange" in fruits)
print("Orange" not in fruits)

# 5 bitwise operator :- &, |, ^, ~, <<, >>

# > Bitwise & => If Both Are 1 It will give 1 otherwise it will give 0

# > Bitwise | => if both are 0 it will give 0 othrwise it will give 1

print(10 & 20)
print(10 | 20)

# 6 comparison operator :- ==, !=, >, <, >=, <=

# Comparison operators are used to compare two     values. They return the result in True or False.

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# 7 identity operator :- is, is not
# Identity operators are used to check whether two variables refer to the same object or not. They return True or False.

d = [10, 20, 30]
e = a
f = [10, 20, 30]

print(d is e)
print(d is f)
print(d is not f)


