def main():
    try:
        a = int(input("enter a number"))
        print(a)
        return

    except Exception as e:
        print("instead of string use int value")
        return

    finally:
        print("I am inside finally")

main()