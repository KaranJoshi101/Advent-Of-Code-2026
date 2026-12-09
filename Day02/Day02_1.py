#Question: Calculate distance covered by robot
#Solution: Create a hash map of all colors with their respective sequence number,
#           Use that to find distance between every two color in the input.
d = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
with open("./Day02/Day02.txt","r") as file:
    inp = file.read()
dist = 0
chr = 'r'
for i in inp[:len(inp)-1]:
    curr = d[i]-d[chr]
    if curr <= 0:
        dist += 6
    dist += curr
    chr = i
print(dist)