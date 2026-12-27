def quick_sort(numbers):
    if len(numbers)<=1:
        return numbers
    pivot=numbers[-1]
    left=[]
    right=[]

    for i in numbers[:-1]:

        if i <=pivot:
            left.append(i)
        else:
            right.append(i)
    return quick_sort(left)+[pivot]+quick_sort(right)

numbers=[10,30,55,67]
result=quick_sort(numbers)

print("soretd list",result)
