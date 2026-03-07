
# n =5
# for i in range(1,n+1):
#     for j in range(i):
#         if j==0 or j==i-1 or i==n:
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()


n = int(input("Enter n: "))
for i in range(n):
    if(i == 1 or i == n):
        print("*",end="")
    else:
        print(" ",end="")
    print()        