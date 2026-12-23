def main():
    x = int (input("Enter the Number"))

    if x %3==0 and x %5==0:
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

if __name__ == "__main__":
    main()