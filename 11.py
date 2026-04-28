def binarysearch(array,low,high,key):
    if high<low:
        return -1
    mid=(low+high)//2
    if array[mid]==key:
        return mid
    elif array[mid]<key:
        return binarysearch(array,mid+1,high,key)
    else:
        return binarysearch(array,low,mid-1,key)
arr=[1,2,3,4]
low=0
high=len(arr)-1
key=4
pos=binarysearch(arr,low,high,key)
if pos==-1:
    print("nf")
else:
    print("found at:",pos)   