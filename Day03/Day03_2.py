#Question: To count all squares
#Solution: Store coordinates of all # in a single set, since we are not constrained to grid-aligned squares.
#          For each pair of coordinates, find distance vector between them, (dx,dy) = (x2-x1, y2-y1).
#          Rotate this vector 90 degrees, (dx,dy) => (dy,-dx) and then add to the pair to get new pair.
#          Check if the new pair exists in set.
#          If yes, that's a square.
#          We must skip same coordinates selected.
#          This algo counts same square 4 times, so we must divide final result by 4.
with open("./Day03/Day03.txt","r") as file:
    inp = file.read()

i,j = 1,1
l = set()
for char in inp:
    if char == '#':
        l.add((i,j))
    elif char == '\n':
        i += 1
        j = 0
    j += 1
res = 0
for x1,y1 in l:
    for x2,y2 in l:
        if (x1,y1) == (x2,y2):
            continue
        dx = x2-x1
        dy = y2-y1
        
        if (x1+dy,y1-dx) in l and (x2+dy,y2-dx) in l:
            res += 1
    
print(res//4)