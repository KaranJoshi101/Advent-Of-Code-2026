with open("Day01_2.txt", "r") as file:
    inp = file.read()
from collections import Counter
res = 1
for x,freq in Counter(map(int, inp.split())).most_common()[-1:-4:-1]:
    res *= x
print(res)
           
