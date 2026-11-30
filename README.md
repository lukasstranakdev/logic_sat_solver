# 24. Peaceably Co-existing Armies of Queens
On a chess board (with side length n), we need to find if there is a possible placement of 2 armies of queens (each of size k), such that no queen from one army attacks a queen from the other.

## Requirements
- Python 3
- Glucose 4.2.1 (binary of the solver named `glucose` in the project directory)

## Parameters
| Argument | Description |
|---|---|
| `<n>` | side length of the board |
| `<k>` | number of queens of each colour |
| `--board` | print the "chess-board" with the solution |
| `--dimacs` | print the CNF in DIMACS format |
| `--verbose` | print the solver statistics |
| `--glucose` | add path to glucose solver binary |
- only the n parameter is required
- please use the --board flag for human-readable output

- $n \ge 1$
- $0 \le k \le n^2$

## Usage
```python3 sat.py <n> [k] [--board] [--dimacs] [--verbose] [--glucose PATH]```

If k is not given, the script tries k = 0, 1, 2, ... until UNSAT. So it finds the max k for given n.

## Output

Prints SAT or UNSAT, --board is only printed when SAT. If k is omitted, only the board for highest SAT k is printed.

--dimacs and --verbose flags print for every tried k when k is omitted.

The CNF is saved to clauses.cnf (if k is omitted, only CNF for highest k tried)

**Board legend:**
- B: black queen on that square
- W: white queen on that square
- _: empty square

## Examples
```python3 sat.py 5 --board --verbose```

```python3 sat.py 4 3 --board --dimacs --glucose ~/glucose/simp/glucose```

## Decsion variables
For every square $p \in \lbrace 0, \dots, n^2-1 \rbrace$ (squares are numbered row by row):
- b_p: true if and only if a black queen is on square p
- w_p: true if and only if a white queen is on square p

## Constraints
1. At most one queen can sit on a single square

2. Queens of opposing armies CANNOT attack each other, so they:
   - a) cannot share a row
   - b) cannot share a column
   - c) cannot share a diagonal
> Queens of the same colour may "attack" each other

3. The armies consist of k queens each
> In the encoding, it is done such that AT LEAST k queens are in each army (more on that later)

## Encoding
These are the CNF clauses for each rule in *constraints*.
- $p, q$: square indexes (from $0$ to $n^2-1$)
- $`row(p) = \lfloor p/n \rfloor`$: row index of $p$
- $`col(p) = p \bmod n`$: column index of $p$
- $S$: subset of squares

**RULE 1:** $`\neg b_p \lor \neg w_p`$ for every square $p$

**RULE 2a):** $`\neg b_p \lor \neg w_q`$ for all squares $p \ne q$ with $`row(p)=row(q)`$

**RULE 2b):** $`\neg b_p \lor \neg w_q`$ for all squares $p \ne q$ with $`col(p)=col(q)`$

**RULE 2c):** $`\neg b_p \lor \neg w_q`$ for all squares $p \ne q$ with $`| row(p)-row(q) |=| col(p)-col(q) |`$

**RULE 3:** $`\bigvee_{p \in S} b_p`$ and $`\bigvee_{p \in S} w_p`$ for every $S$ of size $n^2-k+1$
> These formulas more precisely mean, that AT LEAST k queens are in each army. This is a sufficient rule to say with certainty that the problem for a given configuration is SAT or UNSAT.

> If the result is UNSAT, we know that the result is UNSAT for army sizes of k or more (so k included). Therefore it is UNSAT for exactly k as well.

> If the result is SAT, we know that we found a model for the CNF with at least k sized armies. By removing queens (until size k), no clause can become false, as removing a queen, cannot increase the amount of attacked squares or create a shared square, so the satisfiability still holds. If the model found has more than k queen armies, we can just remove (any) queens from both armies so that the count is k.

## Instances
1. Small, human verifiable SAT instance: ```python3 sat.py 4 2 --board```
   
```shell
WW__
___B
____
__B_

SAT
```

2. Small, human verifiable UNSAT instance: ```python3 sat.py 3 2 --board```

```shell

UNSAT
```

3. Non-trivial SAT instance: ```python3 sat.py 6 5 --board``` (CPU time: ~12 s)

```shell
WW__W_
WW____
_____B
_____B
__B___
__BB__

SAT
```

4. Non-trivial instance: ```python3 sat.py 6 --board``` (CPU time: ~9 min 45 s)

```shell
SAT for k=0
SAT for k=1
SAT for k=2
SAT for k=3
SAT for k=4
SAT for k=5
WW__W_
WW____
_____B
_____B
__B___
__BB__
Max k for n=6 is 5
```

## Experiments
I measured glucose CPU time for n=6 (results for Macbook Air M4, 16GB RAM).

**RESULTS:**
- k=0: 0.002s SAT
- k=1: 0.001s SAT
- k=2: 0.002s SAT
- k=3: 0.013s SAT
- k=4: 0.357s SAT
- k=5: 12.94s SAT
- k=6: 571.56s UNSAT

Time grows extremely quickly with k, as the number of clauses for "at least k queens" rule is calculated with a combination number (which does not scale well): $`\binom{n^2}{n^2-k+1}`$

Thus n=6 is about the largest n solvable in reasonable time.

