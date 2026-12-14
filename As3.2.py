#Function with and without parameter 

def WithParameter(Parameter1):
    print("  ",Parameter1)

def WithOutParameter():
    pass

def main():
    WithParameter("Hi")
    WithOutParameter()

if __name__=="__main__":
    main()