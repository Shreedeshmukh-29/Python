odd = lambda a : a %2 != 0

def main():
    x = int(input("Enter the Number: "))

    result = odd(x)

    if result is True:
        print(x,":Odd Number")
    else:
        print(result)

if __name__ == "__main__":
    main()