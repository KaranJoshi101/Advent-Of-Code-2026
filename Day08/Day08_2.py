#Question: Do the same as part 1, this time from *start*+10^14 position
#Solution: Brute force would take infinite time, instead backtrack from requested position.
#          define a function to find character at each posiition (pos) and call it one by one.
#          for each call the function finds out the section given position belongs to (let's say k) by updating the length it requires to cover that position, (let's say curr=len(seed)+k*(k+1)//2), then its index in that section (let's say idx=curr-pos)
#          then update its position, pos = (k-1) + (curr-1)-pos because of 0-indexing.
#          keep doing it until pos is within the original size of seed.
#          finally find out the character in each of those positions and return the substring.
def find(num):
    while num >= len(seed):
        k = 0
        while True:
            curr = len(seed)+k*(k+1)//2
            if num < curr:
                break
            k+=1

        num = (k-1)+(curr-num-1)
    return num
with open("./Day08/Day08.txt","r") as file:
    inp = file.read().split('\n')
seed = inp[0].split(': ')[1]
start = int(inp[1].split(': ')[1])+100000000000000
length = int(inp[2].split(': ')[1])
res = ''
for cnt in range(length):
    res+=seed[find(start+cnt-1)]
print(res)