ChkMini = lambda No1, No2: f"Minimum number is : {No1}" if No1 < No2 else f"Minimum number is : {No2}"

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))
    if(Value1 == Value2):
        print("Both numbers are same")
    else:
        Result = ChkMini(Value1, Value2)
        print(Result)

if __name__ == "__main__":
    main()