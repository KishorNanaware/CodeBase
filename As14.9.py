getMultiplication = lambda value1,value2 :  value1 * value2


def main():
    no1=int(input("Enter first number for multification : "))
    no2=int(input("Enter Second number for multification : "))
    ans=getMultiplication(no1,no2)
    print("Mulitiplication of ",no1," and  ",no2," is ",ans)

if __name__=="__main__":
    main()