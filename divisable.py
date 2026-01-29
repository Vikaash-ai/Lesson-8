print("Please enter a Numerator and also a Denomotor")

numn = int(input("Please Enter the Numerator: "))
numd = int(input("Please Enter the Denometor: "))

divisable = numn%numd

if divisable==0:
    print(f"The Numerator and Denomator is Divisable and the result is {divisable}")
else:
    print(f"The Numerator and Denomator is not Divisable and the result is {divisable}")