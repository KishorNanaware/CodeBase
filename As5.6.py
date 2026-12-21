def printTypeNone(values):
    return type(values)


def main():
    x=None
    typeofX=printTypeNone(x)
    print("Type of X ",typeofX)

    print(x==False)

if __name__ == "__main__":
    main()

 