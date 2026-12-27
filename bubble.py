number=[2,4,6,8,5]
n=len(number)
for i in range(n):
    for j in range(0,n-i-1):
        if number[j]>number[j+1]:
            number[j],number[j+1]=number[j+1],number[j]
print("sorted list",number)


