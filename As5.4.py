def displayBytes(values):
    print(values)

def main():
    ba=bytearray([65,66,67])
    ba[0]=97
    displayBytes(ba)


if __name__ == "__main__":
    main()


