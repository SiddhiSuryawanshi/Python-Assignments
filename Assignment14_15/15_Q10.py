ChkEven = lambda No: (No % 2 == 0)

def main():
    Size = int(input("Enter number of elements : "))
    Data = []

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    FData = list(filter(ChkEven, Data))
    print("Even Numbers are : ", FData)
    print("Count of even numbers : ", len(FData))

if __name__ == "__main__":
    main()