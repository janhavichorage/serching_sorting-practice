number=[10,20,30,40,50]
search=int(input("Enter number to search:"))
low=0
high=len(number)-1
found=False

while low<=high:
    mid=(high+low)//2
    if number[mid]==search:
        print("element found at position :",mid)
        found=True
        break

    elif number[mid]<search:
        low=mid+1
    else:
        high=mid-1

if found==False:
    print("element not found")