def selection(array):
    i=0
    while i<len(array):
        j=i
        k=i+1
        while k<len(array):
            if array[k]<array[j]:
                j=k
            k=k+1
            array[i],array[j]=array[j],array[i]
        i=i+1
array1=[2,9,4,3]
selection(array1)
print(array1)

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
    end=time.time()
    times.append(end-start)
    print("selection",i*1000,"elements in",end-start,"s")
plt.plot(elements,times,label="selection")
plt.grid()
plt.legend()
plt.show()