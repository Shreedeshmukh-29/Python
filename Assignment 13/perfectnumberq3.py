def main ():
    no = int(input("Enter the Number:"))

    x = 0

    for i in range(1,no):
        if (no % i == 0):
            x = x + i

    if x == no:
        print(no,":- This is prime number")
    else:
        print(no,":- This is Not prime number")


if __name__ == "__main__":
    main()