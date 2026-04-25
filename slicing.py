n = int(input("Enter the size of 1st arr:"))
arr1 = [int(input(f"Enter the {i+1} elements of the  arr:")) for i in range(n)]
arr1.sort()
m = int(input("Enter the size of 2nd arr:"))
arr2 = [int(input(f"Enter the {i+1} elements of the  arr:")) for i in range(m)]
arr2.sort()
merged = []
print(arr1)
print(arr2)
i = 0
j = 0
while i < n and j < m :
    if arr1[i] < arr2[j] :
        merged.append(arr1[i])
        i+=1
    else:
        merged.append(arr2[j])
        j+=1
while j < m :
    merged.append(arr2[j])
    j+=1
while i < n :
    merged.append(arr1[i])
    i+=1
print(merged)

