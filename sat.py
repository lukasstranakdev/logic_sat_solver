import sys
from itertools import combinations

n = int(sys.argv[1])
k = int(sys.argv[2])

N = n*n #squares on the board

b = [i for i in range(1,N+1)]       #black nxn board
w = [i for i in range(N+1,2*N+1)]   #white nxn board

cnf = []    #clause list


#same row OR same column OR same diagonal (or same square)
for i in range(N):
    for j in range(N):
        row1 = i//n
        row2 = j//n
        col1 = i%n
        col2 = j%n

        if row1 == row2 or col1 == col2 or abs(col1-col2) == abs(row1-row2):
            cnf.append((-b[i], -w[j]))

#at least k queens (for each color)
for board in [b, w]:
    for subset in combinations(board, N-k+1):
        cnf.append(subset)

with open("clauses.cnf", "w") as f:
    f.write(f"p cnf {2*N} {len(cnf)}\n")
    for clause in cnf:
        for literal in clause:
            f.write(f"{literal} ")
        f.write("0\n")

print(cnf)