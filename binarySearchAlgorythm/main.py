arr = [1,2,4,5,7,9,]
num = int(input("  >> "))

# setting brackets
hi = len(arr)
lo = arr[0]

# incrementing overflow value
n=0

while n<len(arr):
    # find middle
    mid = lo + (hi - lo) // 2
    
    # setting brackets
    if num == arr[mid]:
        break
    elif num > arr[mid]:
        lo = mid
    elif num < arr[mid]:
        hi = mid
        
    # incrementing overflow value
    n+=1

print("bin.search() --complete\nitem: ",num," = list[",mid,"]",sep="")
