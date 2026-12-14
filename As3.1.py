#Function to accepect two variable and return result
def Multipilcation(No1,No2):
    ans=0
    ans=No1*No2
    return ans

def main():
    Number1=int(input("Enter first Number "))
    Number2=int(input("Enter Second Number "))
    result=Multipilcation(Number1,Number2)
    print(" Result of Multiplication ",result)


if __name__=="__main__":
    main()    