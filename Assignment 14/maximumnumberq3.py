max = lambda x,y : x if x > y else y

def main():
    a = int(input("Enter the first Number: "))
    b = int(input("Enter the second Number: "))

    result = max(a,b)

    print("Maximum Numbar is: ", result)

if __name__ == "__main__":
    main()