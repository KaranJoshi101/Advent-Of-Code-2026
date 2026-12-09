#Question: To find product of least frequently occurring three numbers
#Solution: Make a frequency hash map, sort it and extract last three numbers
with open("./Day01/Day01.txt", "r") as file:
    inp = file.read()
from collections import Counter
res = 1
for x,freq in Counter(map(int, inp.split())).most_common()[-1:-4:-1]:
    res *= x
print(res)
           
