class Solution:
    def check(self,nums) -> bool:
        tmp=True
        for i in range(len(nums) - 1):
            if nums[i] < nums[i + 1] and tmp:
                tmp=True
            else:
                tmp=False
        return tmp


nums=[2,4,3]
num1=Solution()
result=num1.check(nums)
print(result)

            
    
            