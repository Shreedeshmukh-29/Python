def checkgreater(a,b):
    return max(a,b)

def main():
    x = int(input("Enter the first Number:"))
    y = int (input("Enter the second Number:"))

    result = checkgreater(x,y)

    print(result,"Is Greater")
if __name__ == "__main__":
    main()