#Question: Rearrange the sequence to find farthest distance possible
#Solution: For each color, store the sequence of farthest color
#           Create a frequency map of input colors
#           Start with red and use the stored sequence to find the count of next farthest color from frequency hashmap
from collections import Counter
with open("./Day02/Day02.txt","r") as file:
    inp = file.read()
size = len(inp)-1
c = Counter(inp)
e = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
d = {'r':'vbgyo', 'o':'', 'y':'o', 'g':'yo', 'b':'gyo', 'v':'bgyo'}
chr = 'r'
res = 0
scan = 0
if c['r']:
    res += 6
    scan += 1
while scan<size:
    res += (c[chr]-1)*6
    scan += c[chr]-1
    for i in d[chr]:
        if c[i]:
            curr = e[i]-e[chr]
            if curr<=0:
                curr += 6
            res += curr
            scan += 1
            chr = i
            break

print(res)    

