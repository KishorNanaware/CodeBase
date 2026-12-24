getEvenNumber =lambda values: values % 2 == 0 




def main():
    data=[]
    size=int(input("Enter the size for list "))
    for i in range(0,size):
        j=int(input())
        data.append(j)
    ans=[]
    for i in range(0,len(data)):
        if(getEvenNumber(data[i])):
            ans.append(data[i])
    print(" Even list :  ",ans)      

if __name__=="__main__":
    main()