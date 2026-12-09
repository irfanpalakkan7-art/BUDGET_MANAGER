A = float(input ("enter number: "))
B= float(input ("enter second number: "))
operater=str(input("enter an operater[+,-,*,/,%]"))

if operater=="+" :
    result = A+B
    print(round(result, 3))

elif operater == "-":
    result = A-B
    print(round(result, 3))

elif operater =="*":
    result = A*B
    print(round(result, 3))

elif operater =="/":
    result = A/B
    print(round(result, 3))

elif operater =="%":
    result = A%B
    print(round(result, 3))
else :
    print("idiot you put wrong input chack it" )


