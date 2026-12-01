#Taking user input
input("Apna naaam bata:")

first_num = input("Enter the first number:")
second_num = input ("Enter the second number:")

print("first_num:")
print("second_num:")

print(first_num)
print(second_num)
print(first_num + second_num) #this will concatenate the two numbers as they are strings.

name = input("Enter your name:")
print(type(name)) 

#type conversion

age = input("Enter your age:") 
print(type(age)) 

age = int(age)
print(type(age)) #this will convert the string to integer. 

#implicit type conversions
a= 4  #int
b = 6.2   #float
c = a+b
print(c)
print(type(c)) #this  will convert the integer to float and then add  the two numbers and return the result as float.

#explicit type conversions
first_num = input("Enter the first number:")
second_num = input ("Enter the second number:")
result = int(first_num) + int (second_num)
print(result)






