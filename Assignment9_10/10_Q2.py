def Sum(n):
    total = 0

    for i in range(1, n + 1):
        total = total + i

    return total

def main():
    num = int(input("Enter number : "))
    result = Sum(num)
    print("Sum is:", result)

if __name__ == "__main__":
    main()