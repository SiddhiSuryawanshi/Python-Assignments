def multiplicationTable(n):
    for i in range(1, 11):
        print(n * i, end=" ")

def main():
    num = int(input("Enter number : "))
    multiplicationTable(num)

if __name__ == "__main__":
    main()