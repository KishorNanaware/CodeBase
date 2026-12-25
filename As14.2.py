getCube =lambda values :  values * values * values

def main():
    x=int(input("Enter the number for cube :"))
    ans=getCube(x)
    print("Cube of  ",x," is : ",ans)

if __name__=="__main__":
    main() 
