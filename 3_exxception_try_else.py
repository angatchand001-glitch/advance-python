try:
    a = int(input("enter a number"))
    print(a)

except Exception as e:
    print("instead of string use int value")

else:
    print("I am inside else")

    #else runs only when try block executes successfully without any exception