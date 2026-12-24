def main():

    no = int(input("Enter the Number"))

    x = ""

    while no >0:
        a = no % 2

        x = str(a) + x

        no = no // 2

    print(x)


if __name__ == "__main__":
    main()