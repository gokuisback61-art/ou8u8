def bubblesort(array):
    n=len(array)-1
    while n>=1:
        i=0
        while i<n:
            if array[i]>array[i+1]:
                temp=array[i]
                array[i]=array[i+1]
                array[i+1]=temp
            i=i+1
        n=n-1
array1=[8,1,3,5]
bubblesort(array1)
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
    bubblesort(array1)
    end=time.time()
    times.append(end-start)
    print("bubblesort sorted",i*1000,"elements in",end-start,"s")
plt.plot(elements,times,label="bubblesort")
plt.grid()
plt.legend()
plt.show()