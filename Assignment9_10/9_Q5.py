def ChkDivisible(No):
    if No % 3 == 0 and No % 5 == 0:
        print("Divisible by both 3 and 5.")
    else:
        print("Not divisible by both 3 and 5.")

def main():
    num = int(input("Enter a number: "))
    ChkDivisible(num)

if __name__ == "__main__":
    main()