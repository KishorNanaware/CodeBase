getMin =lambda No1,No2: (No1 < No2) == True   
    
def main():
    value1=int(input("Enter first number "))
    value2=int(input("Enter second number "))
    ans=getMin(value1,value2)
    if(ans):
        print("Min number is ",value1)
    else:
        print("Min number is ",value2)
        


if __name__=="__main__":
    main()        
