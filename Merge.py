def merge_sort(num):
    if len(num)<=1:
        return num
    mid=len(num)//2
    left_part=merge_sort ((num[:mid]))
    right_part=merge_sort((num[mid:]))
    return merge(left_part,right_part)
def merge(left,right):
    i,j=0,0

    result=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])

    return result

num=[10,80,30,50,47]
result=merge_sort(num)
print("sorted list",result)
