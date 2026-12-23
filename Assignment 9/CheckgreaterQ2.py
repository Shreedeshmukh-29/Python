def checkgreater(a,b):
    if a>b:
        return a
    else:
        return b
        
    

        
def main():
    x = int(input("Enter the first Number:"))
    y = int (input("Enter the second Number:"))
    
    result = checkgreater(x,y)

    print(result,"is greater")

if __name__ =="__main__":
    main()