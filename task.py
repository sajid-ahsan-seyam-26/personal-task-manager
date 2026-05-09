import datetime
users=[]
def singup():
    print("\n-----sign up----")
    username=input("enter you username")
    password=input("enter your password")
    name=input("enter your name")
    address=input("enter your address")
    age=input("enter your age")

    user={
    "username":username,
    "password":password,
    "name":name,
    "address":address,
    "age":age


    }
    users.append(user)
    def login():
         print("\n--- Login ---")
         username=input("username")
         password=input("apssword")

         for users in user:
            if user["username"]==username and user[password]==password:
                print("login successfull")
                user_menu(user)
                return 
