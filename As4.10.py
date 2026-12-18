def testRange():
    for i in range(1,10):
        print(i ,end=" " )

def testRangeWithStep():
    for i in range(1,10,2):
        print(i ,end=" ")


def main():
    print("Test default range function")
    testRange()
    print()
    print("Test range function with step function step 2")
    testRangeWithStep()



if __name__=="__main__":
    main()                     