def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=merge_sort(arr[mid:])
    right=merge_sort(arr[:mid])
    return merge(left,right)
def merge(la,ra):
    i=0
    j=0
    res=[]
    while i<len(la) and j<len(ra):
        if la[i]<=ra[j]:
            res.append(la[i])
            i+=1
        else:
            res.append(ra[j])
            j+=1
    res.extend(la[i:])
    res.extend(ra[j:])
    return res
array=[1,9,2,8,3,7,4,6,5]
print(merge_sort(array))