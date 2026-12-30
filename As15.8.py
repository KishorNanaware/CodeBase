isNumberDivisibleBy3 = lambda number :   number % 3 ==0

isNumberDivisibleBy5 = lambda number :  number % 5 ==0
    




def main():
    numberListSize=int(input("Enter the size "))
    numberList=[]
    for i in range(0,numberListSize):
        temp=int(input("Enter number :"))
        numberList.append(temp)

    DivBy3=list(filter(isNumberDivisibleBy3,numberList))


    
    DivBy5=list(filter(isNumberDivisibleBy5,DivBy3))

    print(" div by 3 and 5  ",DivBy5)
 
    

if __name__=="__main__":
    main()