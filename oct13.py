def pattern1(n):
    for i in range(n):
        for j in range(n):
            print("*",end='')
        print("\n")

def pattern2(n):
    for i in range(n):
        for j in range(i+1):
            print("*",end='')
        print("\n")

def pattern3(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(j,end='')
        print("\n")

def pattern4(n):
    for i in range(n):
        for j in range(i+1):
            print(i+1,end='')
        print("\n")

def pattern5(n):
    for i in range(n):
        for j in range(n-i):
            print("*",end='')
        print("\n")

def pattern6(n):
    for i in range(n):
        for j in range(n-i):
            print(j+1,end='')
        print("\n")

def pattern7(n):
    for i in range(n):
        for j in range(n-i-1):
            print(" ",end='')
        for j in range(2*i+1):
            print("*",end='')
        for j in range(n-i-1):
            print(" ",end='')
        print("\n")

def pattern8(n):
    for i in range(n):
        for j in range(i):
            print(" ",end='')
        for j in range((2*n)-((2*i)+1)):
            print("*",end='')
        for j in range(i):
            print(" ",end='')
        print("\n")

def pattern9(n):
    for i in range(n):
        for j in range(n-i-1):
            print(" ",end='')
        for j in range(2*i+1):
            print("*",end='')
        for j in range(n-i-1):
            print(" ",end='')
        print("\n")
    for i in range(n):
        for j in range(i):
            print(" ",end='')
        for j in range((2*n)-((2*i)+1)):
            print("*",end='')
        for j in range(i):
            print(" ",end='')
        print("\n")

#brute
def pattern10(n):
    for i in range(n):
        for j in range(i+1):
            print("*",end='')
        print("\n")
    for i in range(n-1,0,-1):
        for j in range(i):
            print("*",end='')
        print("\n")

#better
def pattern101(n):
    for i in range(2*n):
        if(i<n):
            for j in range(i+1):
                print("*",end='')
            print("\n")
        else:
            for i in range(i,2*n-1):
                print("*",end='')
            print("\n")
print(pattern101(5))