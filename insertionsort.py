def insertion(array):
    for i in range(1,len(array)):
        key=array[i]
        j=i-1
        while j>=0 and key<array[j]:
            array[j+1]=array[j]
            j-=1
        array[j+1]=key
array1=[1,9,3,5]
insertion(array1)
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
    insertion(array1)
    end=time.time()
    times.append(end-start)
    print("insertion",i*1000,"elements in",end-start,"s")
plt.plot(elements,times,label="insertion")
plt.grid()
plt.legend()
plt.show()        
            
