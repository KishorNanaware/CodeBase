#Function to retun value and type of default return
def main():
    no1=int(input("Enter number "))   
    ans=display(no1)
    print(" ans ",ans)
    print(" Type of Ans ",type(ans))

def display(no1):
    if(no1>0):
        return "it positive number"
    return




if __name__=="__main__":
    main()
    