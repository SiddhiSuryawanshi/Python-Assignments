ChkDivisible = lambda No: (No % 3 == 0 and No % 5 == 0)

def main():
    Size = int(input("Enter number of elements : "))
    Data = []

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    FData = list(filter(ChkDivisible, Data))
    print("Data after filter : ", FData)

if __name__ == "__main__":
    main()