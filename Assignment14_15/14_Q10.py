ChkLargest = lambda No1, No2, No3: No1 if (No1 > No2 and No1 > No3) else No2 if (No2 > No3) else No3

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))
    Value3 = int(input("Enter third number : "))
    if(Value1 == Value2 == Value3):
        print("All numbers are same")
    else:
        Result = ChkLargest(Value1, Value2, Value3)
        print("Largest number is :", Result)

if __name__ == "__main__":
    main()