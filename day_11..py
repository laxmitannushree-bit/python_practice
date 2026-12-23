#CREATING STRINGS

c = 'Hello'
print(c)

c = "Hello"
print(c)

message = """Hello!
Welcome to Python Programming.
Let's learn strings."""
print(message)

c = str("hello")
print(c)


#ACCESSING SUBSTRING FROM A STRING
# Concept of Indexing
#Positive Indexing
def positive_indexing():
    name = "PYTHON"
    print(name[0])
    print(name[1])
    print(name[2])

#Negative Indexing
def negative_indexing():
    name = "PYTHON"
    print(name[-1])
    print(name[-2])
    print(name[-3])

#String Slicing


#synatx:- [start:stop:step]
def string_slicing():
    name = "PYTHON"
    print(name[0:3])
    print(name[2:5])
    print(name[-4:-1])
#using step
    print(name[0:6:2])

def reversing_a_string():
    name = "PYTHON"
    print(name[::-1])

reversing_a_string()

#Editing a string
def editing_a_string():
    name = "PYTHON"
    new_name = "J" + name[1:]
    print(new_name)

editing_a_string()

#Deleting a string
def deleting_a_string():
    name = "PYTHON"
    new_name = name[:2] + name[3:]
    print(new_name)

deleting_a_string()






