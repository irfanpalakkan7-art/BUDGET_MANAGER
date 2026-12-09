"""
name=str(input("enter name:"))

while name=="":
    print("you not enter name")
    name=str(input("enter name:"))
print(f"welcome {name}")

"""
#----------------------------------------------------
"""
name=str(input("Enter your favorite food you like.(q to quit):"))

while  not name == "q":
    print("another favorite food ")
    name = input("Enter: ")


print("bye see you again!") 
"""        


#----------------------------------------------------
"""
num = int(input("number 1 to 10: "))

while num<1 or  num > 10 or num < 5:
    print(f"not {num} valid")
    num = int(input("number 1 to 10: "))

print(f" ( {num} )valid number")    
"""

#-----------------------------------------------------------------------------



while True :
    principle = float(input("enter principle amount: "))
    if principle < 0:
        print("enter valid principle amount! ")
    else:
        break


while True :
    rate = float(input("enter interet rate: "))
    if rate < 0:
        print("enter valid interest rate ! ")      
    else:
        break


while True :
    time = int(input("enter time in years: "))
    if time < 0:
        print("enter valid time! ")  
    else:
        break     

total = (principle * pow((1 + rate / 100), time))

print(f"final amount ₹{total:.2f} ")
