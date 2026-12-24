def Odd(n):
    for i in range(1, n + 1, 2):
        print(i, end=" ")


def main():
    num = int(input("Enter number : "))
    Odd(num)


if __name__ == "__main__":
    main()