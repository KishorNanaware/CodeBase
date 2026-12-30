getAddtion = lambda valu1,value2:  value2 + valu1


def main():
    no1=int(input("Enter the 1st number for addition : "))
    no2=int(input("Enter the 2nd number for addition : "))
    ans=getAddtion(no1,no2)
    print("Addition of two number  ",ans)

if __name__=="__main__":
    main()