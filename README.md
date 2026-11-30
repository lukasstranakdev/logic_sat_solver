# 24. Peaceably Co-existing Armies of Queens
On a chess board (with side length n), we need to find if there is a possible placement of 2 armies of queens (each of size k), such that no queen from one army attacks a queen from the other.

## Requirements
- Python 3
- Glucose 4.2.1 (binary of the solver named `glucose` in the project directory)

## Parameters
| Argument | Description |
|---|---|
| `<n>` | side length of the board |
| `<k>` | minimum number of queens of each colour |
| `--board` | print the "chess-board" with the solution |
| `--dimacs` | print the CNF in DIMACS format |
| `--verbose` | print the solver statistics |
| `--glucose` | add path to glucose solver binary |
- only the n parameter is required

## Usage
```python3 sat.py <n> [k] [--board] [--dimacs] [--verbose] [--glucose PATH]```

## Examples
```python3 sat.py 5 --board --verbose```

```python3 sat.py 4 3 --board --dimacs --glucose ~/glucose/simp/glucose```

## Decsion variables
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
This is a description of the logical encoding of each rule mentioned in *constraints*.

**RULE 1:**
Test: $n^2$
