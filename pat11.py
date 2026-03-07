n = int(input("Enter the n value:"))
for i in range(1,n+1):
    for j in range(i):
        if j==0 or j==i-1 or i == n:
            print("*",end="")
        else:
            print(" ",end=" ")
    for s in range(2*(n-i)):
        print(" ",end="")
    for  k in range(i):
        if k==0 or k==i-1 or i == n:
            print("*",end="")
    print()
for i in range(n-1,0,-1):
    for j in range(i):
        if j==0 or j==i-1 or i == n:
            print("*",end="")
        else:
            print(" ",end="")
    for s in range(2*(n-i)):
        print(" ",end="")
    for k in range(i):
        if k==0 or k==i-1 or i == n:
            print("*",end="")
        else:
            print(" ",end="")
    print()
