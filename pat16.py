n = int(input("Enter n: "))

# Way 1
for i in range(1,n+1):
    for j in range(i):
        print(j,end="")
    print()

# pat17
for i in range(n,0,-1):
    print("@"*i)

# Way 2
for i in range(1,n+1):
    print