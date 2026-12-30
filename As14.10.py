
getMaxofTwo=lambda value1,value2:value1>value2
       
def main():
    no1=int(input("Enter 1st number for comparsion :"))
    no2=int(input("Enter 2nd number for comparsion :"))
    no3=int(input("Enter 3rd number for comparsion :"))
    if (getMaxofTwo(no1,no2)):
        if(getMaxofTwo(no1,no3)):
            print(no1,"  is highest number ")
        else:
            print(no3,"  is highest number ")
    else:
        if(getMaxofTwo(no2,no3)):
                    print(no2,"  is highest number ")
        else:
                    print(no3,"  is highest number ")
     

if __name__=="__main__":
    main()
    