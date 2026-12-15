#Difference between print and return

def addation_return(no1, no2):
    return no1 + no2

def display_result(no1,no2):
    print(no2+no1)

def main():
    no1=int(input("Enter first number "))   
    no2=int(input("Enter 2nd number "))   
    ans=addation_return(no1,no2)
    print(ans)
    display_result(no2,no1)

if __name__=="__main__":
    main()    