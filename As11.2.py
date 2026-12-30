     


def main():
    pass
    values=int(input("Enter number to count digit :"))
    print(" input  :",values)
    count=0
    while values>0 :
        values =values // 10
        count=count + 1
    print("output:   ",count)    


if __name__=="__main__":
    main()