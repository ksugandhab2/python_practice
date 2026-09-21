
# pseudo code
# input="automation"
# s=list(input)
# frequency={}
# for char in s:
#     if char in frequency:
#         frequency[char]+=1
#     else:
#         frequency[char]=1

# print(frequency)

def frequencychar(s:str)->dict:
    frequency={}
    for char in s:
        if char in frequency:
            frequency[char]+=1
        else:
            frequency[char]=1

    return frequency

if __name__=="__main__":
    word="automation"
    print(frequencychar(word))