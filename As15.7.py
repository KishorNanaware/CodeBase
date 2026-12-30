getFilterList = lambda  value:  (len(value) > 5 )
          


def main():
     strlistSize=int(input("Enter the size for number of string :"))
     strList=[]
     for i in  range(0,strlistSize):
          tempStr=input("Enter string for comparsion :")
          strList.append(tempStr)

     print(strList)      
    
     filterList=list(filter(getFilterList,strList))
     print(filterList)
     
     
     


if __name__=="__main__":
    main()