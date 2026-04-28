def linearsearch(array,element):
    i=0
    while i<len(array):
        if array[i]==element:
            return i
        i=i+1
    rteurn -1
arr=[2,8,3,5]
key=2
pos=linearsearch(arr,key) 
if pos==-1:
    print("element not present")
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
    linearsearch(arr,2)
    end=time.time()
    times.append(end-start)
    print("linearsearch",i*1000,"elements in",end-start,"s")
plt.plot(elements,times,label="linearsearch")
plt.grid()
plt.legend()
plt.show()