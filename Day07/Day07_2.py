#Question: Find the coordinates of point 'X'
#Solution: Using the solution of first part, we didn't find 'X', so there are some dependencies among the instructions
#          Rather than going for each instruction one by one, we convert them into a matrix of linear equations, then solve it using gaussian elimination.
#          After finding out that there are 915 points, we create a matrix of 917 columns (915 variables + 2 coordinates as solution) and rows = n(instructions)
#          Now, each instruction is processed to be converted into a linear equation as a matrix row.
#          Once the matrix is created, apply gaussian elimination, then find out the last two columns in the row where 'X' coefficient was 1.
with open("./Day07/Day07.txt","r") as file:
    inp = file.read().split('\n')
d = dict()
count = 0
for i in inp:
    if 'at' in i:
        x,y = i.split(' is at ')
        if x not in d:
            d[x] = count
            count += 1
    elif 'from' in i:
        x,y = i.split(' is ')
        a,b = y.split(' from ')
        if x not in d:
            d[x] = count
            count += 1
        if b not in d:
            d[b] = count
            count += 1
    else:
        x,y = i.split(' is between ')
        a,b = y.split(' and ')
        if x not in d:
            d[x] = count
            count += 1
        if a not in d:
            d[a] = count
            count += 1
        if b not in d:
            d[b] = count
            count += 1
# print(d)
m = [[0] * 917 for _ in range(len(inp))]
i = 0
while i < len(inp):
    if 'at' in inp[i]:
        x,y = inp[i].split(' is at ')
        a,b = map(int,y.split(','))
        m[i][d[x]] = 1
        m[i][-2] = a
        m[i][-1] = b
    elif 'from' in inp[i]:
        x,y = inp[i].split(' is ')
        a,b = y.split(' from ')
        dx,dy = map(int,a.split(','))
        m[i][d[x]] = 1
        m[i][d[b]] = -1
        m[i][-2] = dx
        m[i][-1] = dy
    else:
        x,y = inp[i].split(' is between ')
        a,b = y.split(' and ')
        m[i][d[x]] = 2
        m[i][d[a]] = -1
        m[i][d[b]] = -1
    i += 1
def gaussian(m, n):
    rows = len(m)
    cols = n + 2
    pivot_cols = []
    r = 0

    for c in range(n):
        if r == rows:
            break

        p = max(range(r, rows), key=lambda i: abs(m[i][c]))

        if abs(m[p][c]) < 1e-10:
            continue

        m[r], m[p] = m[p], m[r]

        div = m[r][c]
        for j in range(c, cols):
            m[r][j] /= div

        for i in range(rows):
            if i != r:
                factor = m[i][c]
                for j in range(c, cols):
                    m[i][j] -= factor * m[r][j]

        pivot_cols.append(c)
        r += 1

    return m, pivot_cols
result, pivot_cols = gaussian(m, len(d))
col = d["X"]
row = pivot_cols.index(col)
print(result[row][-2], result[row][-1])
