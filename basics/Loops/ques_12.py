txt="Loops are Fun!"
list1=["a","e","i","o","u"]
v_count=0
c_count=0
for char in txt:
    if  char in list1:
        v_count=v_count+1
    elif char.isalpha():
        c_count+=1
        
print(f"vowel = {v_count}")
print(f"consonant = {c_count}")
    