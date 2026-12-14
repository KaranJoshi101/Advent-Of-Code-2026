#Question: Find out coordinates of 'SHOVEL'
#Solution: Start with segregating the three types of instructions into 'at', 'frm', 'btwn'
#          Get known coordinates from 'at' instructions
#          Then, go through the 'frm' and 'btwn' instructions again and again until no additional info is possible
#          Finally, check if the 'SHOVEL' point coordinates got evaluated. If yes, return the coordinates.
with open("./Day07/Day07.txt","r") as file:
    inp = file.read().split('\n')
at, frm, btwn = [],[],[]
#LET'S segregate the instructions
for i in inp:
    if 'is at' in i:
        at.append(i)
    elif 'from' in i:
        frm.append(i)
    else:
        btwn.append(i)
#first i want coordinates
d = dict()
for i in at:
    x,y = i.split(' is at ')
    d[x] = list(map(int,y.split(',')))

#let's go through between and from again and again
change = True
while change:
    change = False
    for i in btwn:
        x,y = i.split(' is between ')
        a,b = y.split(' and ')
        if x not in d and a in d and b in d:
            d[x] = [(d[a][0]+d[b][0])//2, (d[a][1]+d[b][1])//2]
            change = True
      
    for i in frm:
        x,y = i.split(' is ')
        a,b = y.split(' from ')
        dx,dy = map(int, a.split(','))
        if x not in d and b in d:
            d[x] = [d[b][0]+dx,d[b][1]+dy]
            change = True
           
    # print(len(d))
print(d['SHOVEL'])

