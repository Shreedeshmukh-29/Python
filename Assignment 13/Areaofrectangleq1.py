def multiplication (x,y):
    return(x*y)

def main():
    a = int(input("enter the lenght of rectangle: "))
    b = int(input("Enter the width of rectangel: "))

    Area = multiplication (a,b)

    print("Area of Rectangle is: ", Area)

if __name__ == "__main__":
    main()