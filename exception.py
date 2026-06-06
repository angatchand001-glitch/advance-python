try:
    a = int(input("enter a number"))
    print(a)

except ValueError as v:
    print("that was value error")

except Exception as e:
    print("instead of string use int value")
