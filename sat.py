import sys
import argparse
from itertools import combinations
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("n", type=int)
parser.add_argument("k", type=int, nargs="?")   #k is optional
parser.add_argument("--dimacs", action="store_true")
parser.add_argument("--verbose", action="store_true")
parser.add_argument("--no-board", dest="board", action="store_false", default=True)
parser.add_argument("--glucose", default="./glucose")
args = parser.parse_args()

n = args.n

N = n*n                             #squares on the board

if n < 1 or (args.k is not None and not 0 <= args.k <= N):
    sys.exit("ERROR: Invalid arguments.")

b = [i for i in range(1,N+1)]       #black nxn board
w = [i for i in range(N+1,2*N+1)]   #white nxn board

base_cnf = []                            #clause list

#same row OR same column OR same diagonal (or same square)
for i in range(N):
    for j in range(N):
        row1 = i//n
        row2 = j//n
        col1 = i%n
        col2 = j%n

        if row1 == row2 or col1 == col2 or abs(col1-col2) == abs(row1-row2):
            base_cnf.append((-b[i], -w[j]))

def solve_k(k):
    cnf = base_cnf.copy()
    #at least k queens (for each color)
    for board in [b, w]:
        for subset in combinations(board, N-k+1):
            cnf.append(subset)

    #write cnf file for glucose
    with open("clauses.cnf", "w") as f:
        f.write(f"p cnf {2*N} {len(cnf)}\n")
        for clause in cnf:
            for literal in clause:
                f.write(f"{literal} ")
            f.write("0\n")

    #prints cnf in dimacs format
    if args.dimacs:
        with open("clauses.cnf", "r") as f:
            print(f.read())

    #run glucose folder on the file
    sat = subprocess.run(f'"{args.glucose}" -model -verb={int(args.verbose)} clauses.cnf', shell=True, capture_output=True, text=True)

    #print statistics
    if args.verbose: print(sat.stdout)

    if sat.returncode == 20: return None                        #on UNSAT
    if sat.returncode != 10: sys.exit("ERROR: Glucose error.")  #on SAT/UNSAT fail

    #on SAT
    dimacs_model = sat.stdout.splitlines()[-1]
    model = [int(i) for i in dimacs_model[2:-2].split(" ")]
    return model

#prints human-readable chess board
def print_board(model):
    global n, N
    for i in range(n):
        for j in range(n):
            idx = i*n + j
            if model[idx] > 0: print("B", end="")
            elif model[N+idx] > 0: print("W", end="")
            else: print("_", end="")
        print()

#if k is given as a parameter
if args.k is not None:
    model = solve_k(args.k)
    if model is None:
        print("\nUNSAT")
    else:
        if args.board: print_board(model)
        print("\nSAT")

#else find highest k possible for given n
else:
    for k in range(N+1):
        result = solve_k(k)
        if result is None: break
        best_k = k
        model = result
        print(f"SAT for k={k}")

    if args.board: print_board(model)
    print(f"Max k for n={args.n} is {best_k}")
