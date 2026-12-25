min = lambda x,y : x if x<y else y

def main():
    a = int(input("Enter the first Number: "))
    b = int(input("Enter the second Number: "))

    result = min(a,b)

    print("Minimum Number is: ",result)

if __name__ == "__main__":
    main()