def main():
    No = int(input("Enter the Number:"))

    result = 0

    for i in range (1, No+1):
        if No % i == 0:
            result = result + 1

    if result == 2:
        print(No,"It is a Prime Number")
    else:
        print(No, "It is a Non-Prime Number")

if __name__ == "__main__":
    main()
