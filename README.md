# GUESING THE NUMBER EVOLUTION

## GOAL:

Evolving a set of binary strings until any one represents the target number, that is number 42

We are implementing a python code for matching target value using evolutionary algorithms. We will be using binary representation (0s & 1s) to represent a number. The concepts here used are: selection, crossover and mutation.
This is inspired form the evolution concept, a DNA evolution. The [1, 0, 1, 0, 1, 0] is the Genotype (internal DNA). The number 42 is the Phenotype (outward characteristic).

Before selection we use a function called fitness function, to determine how good the individual is. The closer to the target 42 the higher the fitness.
The formula:
Fitness =1/(|target - guess|+1)

- Target – guess is the error evaluation, if guess is 42, then target -guess is 0 (42-42), then the error is 0, fitness = 1/1 = 1.0(this is the maximum)
- If the guess is 0, then fitness = 1/43 = 0.02
- If the fitness function is poor, then the evolution will fail.

Selection, a process where we pick 2 random individual and return with a one best individual. This is similar to the survival of fitness.

Crossover and mutation, in crossover (single point crossover) we split the two parents head and tail respectively and produces one child, where as in mutation we flip the bits based on the mutation rate (a probability that a bit can flip). Without mutation the genes or the binary set are limited on whatever the random state it was produced, and there won’t be any genetic variety. In other words, the crossover creates a hope of better child and mutation prevents a stagnation and introduces new possibilities.
We also used elitism strategy, where we keep the best performing individual form present generation to future generation.

---

By combining these concepts or process, we build a program that doesn’t guesses the number randomly. It learns, it keeps what worked(elitism), it explores new combinations(crossover), it tries different ideas of possible outcomes(mutation) until it evolve into the target number 42.
