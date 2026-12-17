arr = [5, 10, 15, 25, 30, 35]

pos = 3



for i in range(len(arr)-pos):
     arr[i+pos]=arr[i] 
for j in range(0,pos):
    arr[j] = 0

print(arr)