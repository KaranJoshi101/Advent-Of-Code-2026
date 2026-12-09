#Question: Minimum no. of instructions for all strings joined together to generate one barcode.
#Solution: Concatenate all strings together and apply the previous logic.
with open("./Day04/Day04.txt","r") as file:
    curr = "".join(file.read().split())
result = 0
k = 1

while k <= len(curr):
    check = True
    i = 0
    d = dict()
    while i < len(curr):
        if curr[i] == '?':
            i += 1
            
        elif i%k not in d:
            d[i%k] = curr[i]
            i += 1
            
        elif d[i%k] == curr[i]:
            i += 1
            
        else:
            check = False
            break
        
    # print(check, k, d, i)
    if check:
        result += k
        break
    k += 1
print(result)


