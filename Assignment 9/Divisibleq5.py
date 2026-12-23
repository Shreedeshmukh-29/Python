def div(x):
    return (x%3 == 0 and x%5 ==0)

    
def main():
    result = div (int(input("enterthe number:")))

    if result:
        True
        print("Divisible by 3 and 5")
    else:
        print("not divisible")

if __name__=="__main__":
    main()