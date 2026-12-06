with open("Day01_1.txt", "r") as file:
    inp = file.read()
from collections import Counter
res = 1
for x,freq in Counter(map(int, inp.split())).most_common(3):
    res *= x
print(res)
           
