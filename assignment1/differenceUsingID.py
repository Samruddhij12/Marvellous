a = 10
b = 20 

print("ID of a:", id(a))
print("ID of b:", id(b))

a = [10]
b = [20]

print("ID of arraya:", id(a))
print("ID of array b:", id(b))

#id() function returns objects identity of a variable. It is unique and constant for this object during its lifetime. 
#The id() function returns the identity of the object. This is an integer which is guaranteed to be unique and constant for this object during its lifetime. 
#Two objects with non-overlapping lifetimes may have the same id() value.