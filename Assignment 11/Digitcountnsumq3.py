def main():

    no = int(input("Enter the Number"))

    sum = 0

    while (no>0):
        a = no%10
        sum = sum+a
        no = no//10

    print("Digit Count Sum:",sum)

if __name__ == "__main__":
    main()