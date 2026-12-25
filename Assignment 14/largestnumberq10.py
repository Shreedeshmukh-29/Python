larg = lambda x,y,z : max (x,y,z)

def main():
    a = int(input("Enter the First Nuber: "))
    b = int(input("Enter the Second Number"))
    c = int(input("Enter the third Number"))
    
    result = larg (a,b,c)
    
    print("Largest number is: ",result)

if __name__ == "__main__":
    main()