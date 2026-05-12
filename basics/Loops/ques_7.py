numbers = [12, 75, 150, 27, 180, 145, 525, 50]
for i in numbers:
    if i > 150 :
        continue
    if i > 500:
        break
    if i % 5 == 0:
        print(i)
    
print("2nd approach")
for i in range(len(numbers)):

    if numbers[i] > 150 :
        continue

    if numbers[i] > 500:
        break
    if numbers[i] % 5 == 0:
        print(i, numbers[i])

