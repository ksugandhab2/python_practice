def frequency_word(sentence:str)->dict:
    words={}
    s=sentence.split(" ")
    print(s)

    for word in s:
        if word in words:
            words[word]+=1
        else:
            words[word]=1
    return words


if __name__=="__main__":
    sentences="python is easy and python is powerful"
    print(frequency_word(sentences))