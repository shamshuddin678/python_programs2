def first_diff(s1,s2):
    if(len(s1) == len(s2) and s1 != s2):
        return -1
    else:
        return f"the strings are identical {len(s1)}"


s1 = input("Enter s1: ")
s2 = input("Enter s2: ")
first_difF()