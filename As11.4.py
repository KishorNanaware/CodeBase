def main():
    number=int(input("Enter the number to check reverse :"))
    print(" input : ",number)
    reverStr=""
    while number > 0 :
     rem= number % 10
     reverStr = reverStr + (str(rem)) 
     number= number // 10

    print("  out put  :",reverStr)
    

if __name__=="__main__":
    main()