
def main():
    number = int(input("Enter number for to splite it :"))
    print(" Input :",number)
    sum=0
    while number > 0 :
        rem= number % 10
        number= number // 10
        sum= sum + rem 

    print(" Output : ",sum)    

if __name__=="__main__":
    main()