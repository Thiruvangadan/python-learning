name = "Ashwanth"
age = 23
height = 172.5
is_learning = True

print(type(name))
print(type(age))
print(type(height))
print(type(is_learning))

#Taking user input 
a = input("Enter a value : ")
print(type(a))
#Here the output will be "4", Why?? input is always stored as a string, to get into our desired state we make use of type conversion.

#Type Conversion
b = int(input("Enter a value : "))
print(type(b))


x = 15
y = 12
res = x + y
print(res)

