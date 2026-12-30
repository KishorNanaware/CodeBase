
isEven= lambda value :  value % 2==0
     
    


def main():
    no1=int(input("Enter the number to check is it odd or even "))
    ans=isEven(no1)
    if(ans==True):
        print(no1," is Even")
    else:
        print(no1," is odd")    


if __name__=="__main__":
    main()