numbers=[10,20,30,40,50,60]
search=int(input("Enter element for searching:"))
found=False

for i in range(len(numbers)):
    if numbers[i]==search:
        print("Element found at position:",i)
        found=True
        break
if found==False:
    print("element not found")