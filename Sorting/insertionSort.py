a = [22,45,34,5,3,77,43,76]
for i in range(1,len(a)):
    key = a[i]
    j = i - 1

    while j>=0 and a[j] > key:
        a[j+1] = a[j]
        j = j- 1

    a[j+1] = key
print(a)