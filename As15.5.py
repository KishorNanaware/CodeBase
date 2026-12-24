from functools import reduce 

getMax = lambda A,B: A if (A > B)  else  B  




def main():
    numberList=int(input("Enter the size for number of List : "))
    Data = []
    for i in range(0,numberList):
        j=int(input())
        Data.append(j)
    
    max=reduce(getMax,Data)

    print(" Maxium Number   ",max)

if __name__ == "__main__":
    main()