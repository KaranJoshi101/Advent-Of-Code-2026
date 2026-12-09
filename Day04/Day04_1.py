#Question: Minimum number of instructions to regenerate all of the barcodes.
#Solution: For each string, intialize minimum instruction k, to 1.
#          Traverse the string and for each index i, calculate i mod k.
#          Use a hashmap with key as i mod k and value as the character in current string at index i.
#          Compared the stored character with current one, if doesn't match then increment k and repeat.
#          Add valid values of k for each string to get the result.
with open("./Day04/Day04.txt","r") as file:
    inp = file.read().split()
result = 0
for curr in inp:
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

    
