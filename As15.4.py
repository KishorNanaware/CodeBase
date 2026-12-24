from functools import reduce 

def Summation(a,b):
    return a + b

def main():
    size=int(input("enter the size for number for addition :"))
    data=[]
    for i in range(0,size):
        j=int(input())
        data.append(j)
    res=reduce(Summation,data)
    print(" ******  ",res)


if __name__=="__main__":
    main()    