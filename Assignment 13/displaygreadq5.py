def main():

    no = float(input("Enter the Marks: "))

    if no >= 75:
        print("Distinction")
    elif no >= 60:
        print("First Class")
    elif no >= 50:
        print("Second Class")
    else:
        print("Fail")

if __name__ == "__main__":
    main()