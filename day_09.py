#for loop
#for variable in sequence:
    #statements
def for_loop():
 for i in range(5):
    print(i)
def string_iteration():
    name = "Tannu"
    for i in name:
        print(i)

def multiplication_table():
    num = int(input("Enter a number: "))
    for i in range(1,11):
      print(num, "x", i, "=", num*i)


#nested for loops
## jab number of loops pata ho tab for loops lagate hai, aur agar number of loops pata nahi ho to while loop lagate hai.

#for i in sequence:
    #for j in sequence:
        #statements
def nested_for_loop():
    for  i in range(3):
        for j in range(2):
            print(i,j)

def star_pattern():
   row = int(input("Enter a number : "))
   for i in range(1, row+1):
         for j in range(0, i):
             print("*", end=" ")
         print(" ")

star_pattern()



  