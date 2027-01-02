
def main():
    number=int(input("Enter the number for reverse :"))
    temp = number
    temp2=''
    rem=0
    while number > 0:
        rem = number % 10
        number = number // 10
        temp2=temp2+str(rem)

    #print(" Output  ",temp2, "  ",type(temp2))
    intTemp=int(temp2)  
    #print(" Output  ",intTemp, "  ",type(intTemp))
    #print(" Input  ",temp,"  ",type(temp))    

    if(temp==intTemp):
        print(" its palindrom")
    else:
        print(" its not palindrom")






if __name__=="__main__":
    main()