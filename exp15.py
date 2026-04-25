def sum_digits(n):
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return s

print(sum_digits(12))

# a  = list(map(int,input("Enter: ").split()))
# print(a)