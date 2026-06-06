a= int(input("enter a number"))
b= int(input("enter a number"))
if (b==0):
    raise ZeroDivisionError("you can not write zero in denominator specially in division ")
else:
    print(f" division answer is {a/b}")

# example================================

try:
    a= int(input("Enter a number"))
    b= int(input("Enter a number"))
    print(f"division answer is {a/b}")
except ZeroDivisionError:
    print("you can not enter zero in denominator")

except ValueError:
    print("only use integer data not string")

print("thank you")