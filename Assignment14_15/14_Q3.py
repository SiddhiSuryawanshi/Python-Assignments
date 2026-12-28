ChkMax = lambda No1, No2: f"Maximum number is : {No1}" if No1 > No2 else f"Maximum number is : {No2}"

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))
    if(Value1 == Value2):
        print("Both numbers are same")
    else:
        Result = ChkMax(Value1, Value2)
        print(Result)

if __name__ == "__main__":
    main()