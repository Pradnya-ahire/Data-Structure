#b. Create Binary_Search  Function to search any elements in the data set

def BinarySearch(arr,key):
    low =0
    high = len(arr)-1

    while low <= high:
         mid = len(arr)//2

         if arr[mid] == key:
             return mid
         
         elif arr[mid]<key:
             low=mid+1
         else:
             high=mid-1
    return -1

arr = []
n = int(input("Enter Number of Elements: "))
for i in range(1,n+1):
        ele = int(input("Enter elements:"))
        arr.append(ele)
print(arr)

key = int(input("Enter Key: "))
result = BinarySearch(arr,key)        
if result != -1:
    print("Element Found At Index: ",result)
else:
    print("Element Not FOund")