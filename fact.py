import sys
sys.setrecursionlimit(10**6)
def fact(n):
    if(n<0 or int(n)!=n):
        return "not defined"
    elif(n==0 or n==1):
        return 1
    else:
        return n*fact(n-1)
f=int(input("n:"))
print(fact(f))