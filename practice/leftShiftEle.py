arr = [5, 10, 15, 25, 30, 35]

pos = 3

for i in range(len(arr)-pos):
    arr[i] = arr[i+pos]


for j in range(len(arr)-pos, len(arr)):
    arr[j] = 0

print(arr)

