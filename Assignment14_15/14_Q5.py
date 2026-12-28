ChkEven = lambda No : (No % 2 == 0)

def main():
    Value = int(input("Enter a number : "))
    Result = ChkEven(Value)
    print(Result)

if __name__ == "__main__":
    main()