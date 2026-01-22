import random

TARGET = 42
POPULATION_SIZE = 10    
GENE_LENGTH = 6         
MUTATION_RATE = 0.1     

def create_individual():
    return [random.randint(0, 1) for _ in range(GENE_LENGTH)]

def decode(individual):
    binary_string = "".join(str(bit) for bit in individual)
    return int(binary_string, 2)

def calculate_fitness(individual):
    number = decode(individual)
    error = abs(TARGET - number)
    return 1 / (error + 1)

def selection(population):
    contenders = random.sample(population, 2)
    if calculate_fitness(contenders[0]) > calculate_fitness(contenders[1]):
        return contenders[0]
    else:
        return contenders[1]

def crossover(parent1, parent2):
    point = random.randint(1, GENE_LENGTH - 1)
    child_dna = parent1[:point] + parent2[point:]
    return child_dna

def mutate(individual):
    for i in range(len(individual)):
        if random.random() < MUTATION_RATE:
            individual[i] = 1 - individual[i] 
    return individual

def evolve():
    population = [create_individual() for _ in range(POPULATION_SIZE)]
    generation = 1
    found = False

    print(f"Target: {TARGET} (Binary: {bin(TARGET)[2:]})")

    while not found:
        population = sorted(population, key=calculate_fitness, reverse=True)
        best_ind = population[0]
        best_val = decode(best_ind)
        
        print(f"Gen {generation}: Best Value = {best_val} & DNA = {best_ind}")

        if best_val == TARGET:
            print(f"\nWe Found the target 42 in generation {generation}")
            found = True    
            break

        new_population = []
        
        new_population.append(best_ind) 

        while len(new_population) < POPULATION_SIZE:
            parent1 = selection(population)
            parent2 = selection(population)
            child = crossover(parent1, parent2)
            child = mutate(child)
            new_population.append(child)

        population = new_population
        generation += 1

if __name__ == "__main__":
    evolve()