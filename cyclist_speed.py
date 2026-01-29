a = int(input("Please Enter a Speed for Cyclist 1: "))
b = int(input("Please Enter a Speed for Cyclist 2: "))
c = int(input("Please Enter a Speed for Cyclist 3: "))

avg = (a + b + c) / 3
print(f"The total of the average is {avg}")

if avg > a and avg > b and avg > c:
    print("%d is higher that a b and c of the average %d %d %d" %(avg, a, b, c))
elif avg > a and avg> b:
    print("%d is higher that a b and c of the average %d %d" %(avg, a, b))
elif avg > a and avg > c:
    print("%d is higher that a b and c of the average %d %d" %(avg, a, c))
elif avg > b and avg > c:
    print("%d is higher that a b and c of the average %d %d" %(avg, b, c))
elif avg> a:
    print("%d is just higher than the value %d" %(avg, a)) 
elif avg > b:
    print("%d is just higher than the value %d" %(avg, b))
elif avg > c:
    print("%d is just higher than the value %d" %(avg, c))
else:
    print("You have a invalid input!!!!!!!!!!")