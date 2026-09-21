def duplicate_value(my_dict:dict)->dict:
    duplicate=set()
    seen =set()

    for value in my_dict.values():
        if value in seen:
            duplicate.add(value)
        else:
            seen.add(value)

    return duplicate

if __name__=="__main__":
    occur_more=duplicate_value({"a": 10, "b": 20, "c": 10, "d": 30, "e": 20})
    print(occur_more)
