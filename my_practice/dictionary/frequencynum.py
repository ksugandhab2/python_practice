

def frequency_num(nums:list[int])->dict:
    result={}

    for num in nums:
        if num in result:
            result[num]+=1
        else:
            result[num]=1
    return result


if __name__=="__main__":
    my_list=[1, 2, 3, 2, 1, 4, 2]
    print(frequency_num(my_list))