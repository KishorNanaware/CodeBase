getSqureOfList=lambda values : values * values




def main():
    nosList=[]
    nos=int(input("Enter the size of list of memeber "))
    for i in range(nos):
        temp=int(input())
        nosList.append(temp)
    
    squreList=[]
    for i in range(0,len(nosList)):
        j=getSqureOfList(nosList[i])
        squreList.append(j)

    print("Squre of List ",squreList)  

if __name__=="__main__":
    main()
