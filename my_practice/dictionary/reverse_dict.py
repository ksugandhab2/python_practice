def reverse_dict(s:dict)->dict:

    swapped={}

    for k,v in s.items():
        swapped[v]=k
    return swapped

if __name__=="__main__":

    my_dict=reverse_dict({"a": 1, "b": 2, "c": 3})
    print(my_dict)