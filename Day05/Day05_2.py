#Question: Find sum of all unique numbers of atmost four digits generated from infinitely pressing buttons
#Solution: In the part 1 implementation of buttons, add constraint of four digit output.
#          Initialize a set for storing all unique numbers.
#          Maitain a stack, initialized with top='0', then perform a infinite loop until stack becomes empty.
#          In each loop, pop the top of stack, and use all possible buttons in it, store the unique ones back to stack, as well as to a set.
#          Finally, return sum of all numbers.
def conv(x,y):
    match y:
        case '[0->2]':
            return x.replace('0','2')
        case '[bksp]':
            if len(x)==1:
                return '0'
            return x[:len(x)-1]
        case '[4]':
            if x == '0':
                return '4'
            if len(x) == 4:
                return x
            return x+'4'
        case '[oct]':
            check = oct(int(x))[2:]
            if len(check)>4:
                return x
            return check
        case '[1->9]':
            return x.replace('1','9')
        case '[/2]':
            return str(int(x)//2)
        case '[*8]':
            check = str(int(x)*8)
            if len(check)>4:
                return x
            return check
        case '[*9]':
            check = str(int(x)*9)
            if len(check)>4:
                return x
            return check
        case '[*5]':
            check = str(int(x)*5)
            if len(check)>4:
                return x
            return check
        case '[9]':
            
            if x == '0':
                return '9'
            if len(x) == 4:
                return x
            return x+'9'

with open('./Day05/Day05.txt', 'r') as file:
    inp = file.read().split()

s = set()

def simul(x):
    stack = [x]

    while stack:
        curr = stack.pop()

        if curr in s:
            continue

        s.add(curr)

        for i in inp:
            nxt = conv(curr, i)
            if nxt not in s:
                stack.append(nxt)
simul('0')
print(sum(map(int,s)))