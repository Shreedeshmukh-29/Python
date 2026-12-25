div5 = lambda x : x % 5 == 0

def main():
    no = int(input("Enter the Number: "))

    result = div5 (no)

    print(result)

if __name__ == "__main__":
    main()