even = lambda x : x % 2 == 0

def main():
    a = int(input("Enter the nuber: "))

    result = even (a)

    if result is True:
        print (a,":Number is Even")
    else:
        print(result)

if __name__ == "__main__":
    main()
