import sys

n = int(sys.argv[1])
N = n*n

b = [i for i in range(1,N+1)]
w = [i for i in range(N+1,2*N+1)]

cnf = []

for i in range(N):
    for j in range(N):
        row1 = i//n
        row2 = j//n
        col1 = i%n
        col2 = j%n
        if row1 == row2 or col1 == col2 or abs(col1-col2) == abs(row1-row2):
            cnf.append((-b[i], -w[j]))

print(cnf)