def is_nagram(s1:str,s2:str)->str:
    data={}

    
    for char in s1:
        data[char]=data.get(char,0)+1

    for char in s2:
        if char not in data:
            return False


        data[char]-=1

        if data[char] < 0:
            return False
        
    return True

obj=is_nagram("listen","silent")
print(obj)