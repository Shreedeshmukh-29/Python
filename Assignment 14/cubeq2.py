cube = lambda x : x*x*x

def main():
    no = int(input("Enter the Number: "))

    result = cube(no)

    print(no,"Cube is: ",result)


if __name__ == "__main__":
    main()