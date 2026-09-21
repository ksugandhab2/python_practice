def two_sum(nums:list[int],target:int)->int:
    data={}

    for i,num in enumerate(nums):
        diff=target-num
        if diff in data:
            return data[diff],i

        data[num]= i


if __name__=="__main__":
    obj=two_sum([2, 7, 11, 15],9)
    print(obj)
