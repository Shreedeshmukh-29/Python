def main():
    no = input("Enter the Number:")

    ans = ""

    for digit in no:
        ans = digit + ans

    if no == ans:
        print("Number is Palindrome")
    else:
        print("Number is not Palindrome")

if __name__ == "__main__":
    main()