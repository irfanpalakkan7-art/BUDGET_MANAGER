#username 12 character only
#not contain space
#not cotain digits

username= input ("enter username: ")




if len(username) > 12:
    print("your username can't be more than 12 charaters")

elif not username.find(" ")== -1 :
    print("username must not have space")

elif not username.isalpha():
    print("can't use numbers")    

else:
    print(f"welcome {username}")

