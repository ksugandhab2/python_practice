from typing import List


class Search:

    @staticmethod
    def binary_search(nums:List[int] , target:int) ->int:
        l = 0
        r=len(nums) - 1
        while l<=r:
            mid = l + (r-l)//2

            if nums[mid]==target:
                return mid
            elif nums[mid]<target:
                l=mid +1
            else:
                r= mid -1
        return l
    
nums=[2,4,7,9,11]
result=Search.binary_search(nums, 7)
print(result)




    