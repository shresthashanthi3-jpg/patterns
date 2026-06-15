
print("Half Pyramid Pattern of (Numbers):")
m = 1
n = int(input("enter the number of rows: "))
for i in range(n):
    for j in range(i+1):
        print(m, end=" ")
        m+= 1
    print()
