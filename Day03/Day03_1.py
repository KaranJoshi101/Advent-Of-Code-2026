#Question: To count all grid-aligned squares
#Solution: Store coordinates of each #, for each row, a separate array.
#           For each pair of points in same row/array, calculate the distance between them
#           Add that distance to pair of points and check if the new coordinates exist.
#           If yes, that's a square.
with open("./Day03/Day03.txt","r") as file:
    inp = file.read()

i,j = 0,0
l = []
curr = []
for char in inp:
    if char == '#':
        curr.append((i,j))
    if char == '\n':
        i += 1
        j = 0
        l.append(curr)
        curr = []
    else:
        j += 1
l.append(curr)

i = 0
res = 0
while i < len(l):
    j = 0
    while j < len(l[i])-1:
        k = j+1
        while k < len(l[i]):
            d = l[i][k][1]-l[i][j][1]
            if d < len(l)-i and (l[i][j][0]+d,l[i][j][1]) in l[i+d] and (l[i][k][0]+d,l[i][k][1]) in l[i+d]:
                res += 1

            k += 1
        j += 1
    i += 1
print(res)

