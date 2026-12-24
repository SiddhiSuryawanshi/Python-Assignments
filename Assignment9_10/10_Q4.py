def Even(n):
    for i in range(2, n + 1, 2):
        print(i, end=" ")


def main():
    num = int(input("Enter number : "))
    Even(num)


if __name__ == "__main__":
    main()