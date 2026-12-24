def main():
    no = int(input("Enter The Number:"))

    for i in range(1, no + 1):
        if no % i == 0:
            print(i, end=",")


main()
