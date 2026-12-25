getSquare =lambda values :  values * values

def main():
    x=int(input("Enter the number for square :"))
    ans=getSquare(x)
    print("Square of  ",x," is : ",ans)

if __name__=="__main__":
    main() 
