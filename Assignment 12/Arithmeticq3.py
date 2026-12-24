def Arithmetic (x,y):
    ans = 0
    ans = (x/y, x*y, x+y, x-y)
    return ans


def main():
    Value1 = int(input("Enter the Number: "))
    Value2 = int(input("Enter the Number: "))

    result = Arithmetic (Value1,Value2)

    print("Result is: ", result)

if __name__ == "__main__":
    main()