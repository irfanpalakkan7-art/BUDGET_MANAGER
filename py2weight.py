weight = float(input("enter your weight:"))
unit = input ("enter weight in kilogram or pounds? (K or L) ")

if unit == "k":
    weight = weight * 2.205
    unit = "lbs"
    print(f"your weight is {round (weight,2)} {unit}.")
elif unit == "L":
    weight = weight / 2.205
    unit="kgs"
    print(f"your weight is {round (weight,2)} {unit}.")
else:
    print(f"{unit} was not valid")


