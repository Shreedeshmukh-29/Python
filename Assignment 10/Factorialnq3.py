def main():

    No = int(input("Enter the Number:"))

    Fact = 1

    for i in range (No+1):
        Fact = Fact * i

    print("Factorial is:",Fact)

if __name__ == "__main__":
    main()