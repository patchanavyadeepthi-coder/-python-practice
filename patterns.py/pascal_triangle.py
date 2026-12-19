

n = int(input("Enter n value:"))  #Pascal Triangle Pattern7
for i in range(n):
    num = 1

    for j in range(n - i - 1):
        print(" ", end=" ")

    for j in range(i + 1):
        print(num, end="   ")
        num = num * (i - j) // (j + 1)

    print()