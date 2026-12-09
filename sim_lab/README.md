# Probability Simulation Lab

Checking probability results by simulating them in Python, from coin tosses to random walks.

## Parts
- Coin tosses and dice (law of large numbers)
- Monty Hall problem
- Conditional probability
- Random walks
- Final write-up of what I learned

## Part 1: Coin flips and dice

All simulations use a fixed seed, so results are reproducible.

### Task 1: Fair coin
| n | Proportion of heads |
|---|---|
| 10 | 0.4 |
| 100 | 0.61 |
| 1,000 | 0.529 |
| 10,000 | 0.5054 |
| 100,000 | 0.50077 |

Small samples swing a lot, but the proportion settles at 0.5 as n grows: the law of large numbers.

### Task 2: Biased coin

| n | p | Proportion of heads |
|---|---|---|
| 100,000 | 0.3 | 0.30168|


To stimulate any event with 2 possibilites and weighted probability, p, draw a random number between 0 and 1, and check whether it's below p. 

### Task 3: Two dice
| Sum | Simulated | True | Difference |
|---|---|---|---|
| 2 | 0.0274 | 0.0278 | 0.0004 |
| 3 | 0.0548 | 0.0556 | 0.0008 |
| 4 | 0.0842 | 0.0833 | 0.0009 |
| 5 | 0.1112 | 0.1111 | 0.0001 |
| 6 | 0.1384 | 0.1389 | 0.0005 |
| 7 | 0.1677 | 0.1667 | 0.0010 |
| 8 | 0.1382 | 0.1389 | 0.0007 |
| 9 | 0.1116 | 0.1111 | 0.0005 |
| 10 | 0.0831 | 0.0833 | 0.0002 |
| 11 | 0.0558 | 0.0556 | 0.0002 |
| 12 | 0.0276 | 0.0278 | 0.0001 |

With 100,000 rolls, every probability laned within 0.1 of the true value, likely due to the law of large numbers. A sum of 7 was the likeliest, likely as it has the most combination possibilites. 

### Task 4: Waiting for a six
The true expected value is 1/p = 6 rolls. This can be found with a series, or much faster with first-step analysis. E = (1/6)(1) + (5/6)(1 + E). The simulated probability was 5.98559, falling with 0.1 of true value. 

### Task 5: de Méré's problem
| Game | Exact | Simulated | Difference |
|---|---|---|---|
| A: one die, 4 rolls, at least one 6 | 0.5177 | 0.5195 | 0.0018 |
| B: two dice, 24 rolls, at least one double 6 | 0.4914 | 0.4934 | 0.0020 |

**More likely to win: Game A**

Game A wins slightly more than half the time and Game B slightly less, even though at first glance the two look equivalent. This implies that getting double 6 is rarer. Both games average 2/3 hits per round, however the chance of 1 get is not equivalent to the average. 