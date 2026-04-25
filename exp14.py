a =["inches", "yards", "miles", "millimetres", "centi meters","meters", "kilo meters"]
b = [12,1/3,1/5280,304.8,30.48,0.3048,0.0003048]

while True:
    print(num,"feet",num*b[r-1],a[r-1])
    num = int(input("Enter num: "))
    r  = int(input("Enter value: \n 1.inches\n2.yards\n3.miles\n4.millimeters\n5.centimeters\n6.meters\n7.kilometer"))
    
    # if(a == 1):
    #     l = num * b[1]
    #     print(l)
    
    # elif(a == 2):
    #      l = num * b[2]
    #      print(l)

    # elif(a == 3):
    #      l = num * b[3]
    #      print(l)

    # elif(a == 4):
    #      l = num * b[4]
    #      print(l)

    # elif(a == 5):
    #      l = num * b[5]
    #      print(l)              