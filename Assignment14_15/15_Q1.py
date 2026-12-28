Square = lambda No: No * No

def main():
    Size = int(input("Enter number of elements : "))
    Data = []

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Input Data : ", Data)

    FData = list(map(Square, Data))
    print("Data after map : ", FData)

if __name__ == "__main__":
    main()