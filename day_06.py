#correct email-  user@example.com
#password- 123456

def basic_login():
    email = input("Apna email bata: ")
    password = input("Apna password bhi bata: ")

    if email == "user@example.com" and password == "123456":
       print("Welcome!")
    else:
       print("Invalid Credentials")

# agar user ka email sahi hai but password galat, to user ko ek aur baar chance milega password daalne ka and then uske baad Welcome ka message appar hoga.

def login_with_retry():
     
    email = input("Apna email bata: ")
    password = input("Apna password bhi bata: ")

    if email == "user@example.com" and password == "123456":
       print("Welcome!")
    elif email == "user@example.com" and password != "123456":
        print("Invalid Password")
        password =  input("Password firse daal: ")
        if password == "123456":
             print("Finally correct password. Welcome!")
        else:
             print("Still incorrect")    

    else:

        print("Invalid Credentials. Please try again.")    


#to check email whether or not @ is used.
def check_email():
    email = input("Apna email bata: ")
    if "@" in email:
        print("pass")
    else:
        print("fail")

login_with_retry()


