
nums=[4, 4, 0, 0, 1, 1, 1, 2, 2, 5, 5, 5, 5, 5, 9, 9, 6, 6, 4]

result=[]
count=1




for i in range(len(nums)-1):
    if nums[i]==nums[i+1]:
        count +=1
    else:
        result.append((nums[i],count))
        count = 1

result.append((nums[-1],count))
print(max(result, key=lambda x:x[1] ))









