from functools import reduce

def getProduct(value1,value2) :
    return value2 * value1

def main():
    intSize=int(input("Enter size of List :"))
    dataList=[]
    for i in range(0,intSize):
        temp=int(input("Enter the number for product : "))
        dataList.append(temp)

    ans= reduce(getProduct,dataList)

    print(" Product of ",dataList," is  ",ans)





if __name__=="__main__":
    main()