getEvenNumber = lambda values : values  % 2 == 0
        




def main():
    intListSize=int(input("Enter the size for integer list :"))
    data=[]
    for i in range(0,intListSize):
        temp= int(input("Enter the number to check odd / even :"))
        data.append(temp)
    evenList=list(filter(getEvenNumber,data))
    print(" Number  of Even elements : ",len(evenList))    


if __name__=="__main__":
    main() 
