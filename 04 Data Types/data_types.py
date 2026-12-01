# number
print(12 + 13)
print(1.2 + 3.1)
print(2 + 1.0) # if any one operand is decimal number then result will be decimal number
print(2 ** 3) # `**` gives the power

import math # math library gives some predefine methods and properties like `pi`
print(math.pi)

import random # random library provide buitin methods
print(random.random()) # random float between 0.0 and 1.0

print(random.choice([1, 2, 3, 4])) # it gives the one random element from the list

# String

username = "Procoders"

print(len(username)) # gives the length of string

print(username[0])

# username[0] = 'A' # can not update string because strings are immutable it will give `TypeError: 'str' object does not support item assignment`

print(username[-1]) # when you give negative index it start counting from last index

print(username[1:3]) # it starts from 1st index goes to lastIndex-1

print(dir(username))


# list - Mutable, Ordered

mylist = [1, 2, 3]
print(mylist) # print entire list
print(len(mylist)) # gives length of list
print(mylist[2]) # gives the element at 2 index
mylist[0] = 99     # This WORKS. Lists can be changed, unlike strings/tuples

# dictionary - Key : Value

mydict = {'name':'Shiv', 'age': 23}

print(mydict)
print(mydict['name'])

# print(mydict['names']) # if key is not present it will throw `KeyError: 'names'`
# KeyError, because 'names' key doesn't exist
# Safer way: print(mydict.get('names')) -> returns None instead of crashing

# tuple

mytuple = (1, 2, 3)
print(mytuple[0])
# mytuple[0] = 99  # ERROR! Tuples are immutable like strings


