# Dynamic Pattern Program

symbol = input("Enter symbol: ")
rows = int(input("Enter number of rows: "))

print("\nInverted Pattern:")
for i in range(rows, 0, -1):
    print((symbol + " ") * i)

print("\nFull Pyramid:")
for i in range(1, rows + 1):
    print((symbol + " ") * i)