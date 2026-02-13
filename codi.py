rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    # print spaces
    for j in range(rows - i):
        print(" ", end="")
        
    # print stars
    for k in range(i):
        print("*", end="")
        
    print()
