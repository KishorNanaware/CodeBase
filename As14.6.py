
isOdd= lambda value :  value %  2!=0
     
    


def main():
    no1=int(input("Enter the number to check is it odd or even "))
    ans=isOdd(no1)
    if(ans==True):
        print(no1," is Odd")
    else:
        print(no1," is Even")    


if __name__=="__main__":
    main()