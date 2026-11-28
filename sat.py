import sys

n = int(sys.argv[1])
N = n*n

b = [i for i in range(1,N+1)]
w = [i for i in range(N+1,2*N+1)]

cnf = []

for i in range(N):
    for j in range(N):
        if i != j and i//n == j//n:
            cnf.append((-b[i], -w[j]))


print(cnf)
