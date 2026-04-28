def binary(array,low,high,key):
    if high<low:
        return -1
    mid=(low+high)//2
    if array[mid]==key:
        return mid
    elif array[mid]<key:
        return binary(array,mid+1,high,key)
    else:
        return binary(array,low,mid-1,key)
arr=[2,4,8,9]
low=0
high=len(arr)-1
key=4
pos=binary(arr,low,high,key)
if pos==-1:
    print("np")
else:
    print("found at:",pos)
    
import matplotlib.pyplot as plt
import time
import numpy as np
elements=np.array([i*1000 for i in range(1,10)])
plt.xlabel('list length')
plt.ylabel('time complexity')
times=[]
for i in range(1,10):
    a=np.random.randint(1000, size=i*1000)
    start=time.time()
    binary(arr,0,3,4)
    end=time.time()
    times.append(end-start)
    print("binary",i*1000,"elements in",end-start,"s")
plt.plot(elements,times,label="binary")
plt.grid()
plt.legend()
plt.show()
