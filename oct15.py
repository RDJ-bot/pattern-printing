def pattern1(n):
    start = 0
    for i in range(n):
        if i%2 == 0:
            start = 1
        else:
            start = 0
        
        for j in range(i+1):
            print(start,end='')
            start = 1 - start
        print("\n")

def pattern2(n):
    for i in range(n):
        for j in range(i+1):
            print(j+1,end='')
        for j in range(6-(2*i)):
            print(" ",end='')
        for j in range(i,-1,-1):
            print(j+1 ,end='')
        print("\n")

def pattern3(n):
    num = 1
    for i in range(n):
        for j in range(i+1):
            print(num,end=' ')
            num = num+1
        print("\n")

def pattern4(n):
    for i in range(65, 70):  # ASCII values for A to E
        for j in range(65, i + 1):
            print(chr(j), end="")
        print()

print(pattern4(5))