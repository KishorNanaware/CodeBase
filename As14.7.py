isDivisibleBy5=lambda value: value%5==0 



def main():
    no1=int(input("Enter the number to check is divisible by 5 : "))
    ans=isDivisibleBy5(no1)
    if(ans):
        print(no1, ": is divisible by 5")
    else:
        print(no1, ": is not divisible by 5")    

if __name__=="__main__":
    main()