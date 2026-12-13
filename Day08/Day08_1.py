#Question: Repeatedly append, reversed n letters from nth character and return substring of *length* characters starting from *start* position
#Solution: Brute force the append until the string becomes long enough
#          Return the substring
with open("./Day08/Day08.txt","r") as file:
    inp = file.read().split('\n')
seed = inp[0].split(': ')[1]
start = int(inp[1].split(': ')[1])
length = int(inp[2].split(': ')[1])
n = 0
while len(seed)<start+length:
    seed += seed[n:2*n+1][-1::-1]
    n += 1

# print(seed=='abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc')  
print(seed[start-1:start-1+length])