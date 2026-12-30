def isPrime(values):
    for i in range(2,int(values**0.5)+1):
        if values % 2==0 :
            return False
        else:
            return True


def main():
    number=int(input("Enter number to check is prime :"))
    if(isPrime(number)) :
        print(number," is prime")
    else :
        print(number," is not prime")    


if __name__=="__main__":
    main()