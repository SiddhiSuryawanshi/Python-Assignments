def cube(No):
    return No*No*No

def main():
    num = int(input("Enter your number : "))
    result = cube(num)
    print("Cube is : ",result)

if __name__ == "__main__":
    main()