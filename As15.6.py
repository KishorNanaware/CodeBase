from functools import reduce 


getMinimum=lambda value1,value2 : value2 if (value1 > value2) else  value1


def main():
    listSize=int(input("Enter size of list :"))
    numberList=[]
    for i in range(0,listSize):
        temp=int(input(" Enter the number : "))
        numberList.append(temp)


    minNumber=reduce(getMinimum,numberList)

    print(" ------------    ",minNumber)

    



if __name__=="__main__":
    main()