a = 10
b = 10

print(a == b)
print(a is b)  #checks whether they refer to the same object.

print(id(a) == id(b)) #true

#Integer Object Caching (Integer Interning) - Instead of necessarily creating two separate integer objects, CPython reuses the same integer object for small integers.

