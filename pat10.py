
# n =5
# for i in range(1,n+1):
#     for j in range(i):
#         if j==0 or j==i-1 or i==n:
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()


def reverse23(l1):
    left,right = 0,len(l1) - 1
    while(left < right):
        l1[left],l1[right] = l1[right],l1[left]
        left+=1
        right-=1
    return l1
        
l1 = ['s','h','a','m','s','h','u']
print(reverse23(l1))