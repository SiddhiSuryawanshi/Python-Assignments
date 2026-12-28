ChkLength = lambda Name: len(Name) > 5

def main():
    Size = int(input("Enter number of elements : "))
    Data = []

    for i in range(Size):
        Name = input("Enter string : ")
        Data.append(Name)

    print("Input Data : ", Data)

    FData = list(filter(ChkLength, Data))
    print("Data after filter : ", FData)

if __name__ == "__main__":
    main()