#Question: find sum of all unique numbers after pressing atmost three buttons
#Solution: define functionality of all buttons in the input
#          for each case i.e. exact one button, exact two buttons, exact three buttons,
#          implement looping of buttons and store unique numbers in set
#          finally, print the sum of all numbers in the set
def conv(x,y):
    match y:
        case '[0->2]':
            return x.replace('0','2')
        case '[bksp]':
            if len(x)==1:
                return x
            return x[:len(x)-1]
        case '[4]':
            if x == '0':
                return '4'
            return x+'4'
        case '[oct]':
            return oct(int(x))[2:]
        case '[1->9]':
            return x.replace('1','9')
        case '[/2]':
            return str(int(x)//2)
        case '[*8]':
            return str(int(x)*8)
        case '[*5]':
            return str(int(x)*5)
        case '[9]':
            if x == '0':
                return '9'
            return x+'9'

with open('./Day05/Day05.txt', 'r') as file:
    inp = file.read().split()
print(inp)
res = 0
s = set()
#exact one button
for i in inp:
    curr = int(conv('0',i))
    if curr not in s:
        res += curr
        s.add(curr)
    # print(res,i)

#exact two button
for i in inp:
    for j in inp:
        # print(i,j)
        curr = int(conv(conv('0',i), j))
        if curr not in s:
            res += curr
            s.add(curr)

#exact three buttons
for i in inp:
    for j in inp:
        for k in inp:
            # print(i,j,k)
            curr = int(conv(conv(conv('0', i), j), k))
            if curr not in s:
                res += curr
                s.add(curr)
print(res)

           
