import random
import Chromosome as ch


def create_random_list(n_list):
    start = n_list[0] 
    temp = n_list[1:]
    temp = random.sample(temp, len(temp)) 

    temp.insert(0, start) 
    temp.append(start)  
    return temp


def initialization(data, pop_size):
    initial_population = []
    for i in range(0, pop_size):  
        temp = create_random_list(data)
        new_ch = ch.Chromosome(temp)
        initial_population.append(new_ch)
    return initial_population


def selection(population):  
    ticket_1, ticket_2, ticket_3, ticket_4 = random.sample(range(len(population)), 4)

    candidate_1 = population[ticket_1]
    candidate_2 = population[ticket_2]
    candidate_3 = population[ticket_3]
    candidate_4 = population[ticket_4]

    if candidate_1.fitness_value > candidate_2.fitness_value:
        winner = candidate_1
    else:
        winner = candidate_2

    if candidate_3.fitness_value > winner.fitness_value:
        winner = candidate_3
    if candidate_4.fitness_value > winner.fitness_value:
        winner = candidate_4
    return winner 


def crossover_mix(p_1, p_2):
    # cut point scales with tour length (chromosome = start + cities + start)
    one_point = random.randint(2, len(p_1.chromosome) - 2)

    child_1 = p_1.chromosome[1:one_point]
    child_2 = p_2.chromosome[1:one_point]

    child_1_remain = [item for item in p_2.chromosome[1:-1] if item not in child_1]
    child_2_remain = [item for item in p_1.chromosome[1:-1] if item not in child_2]

    child_1 += child_1_remain
    child_2 += child_2_remain

    child_1.insert(0, p_1.chromosome[0])
    child_1.append(p_1.chromosome[0])

    child_2.insert(0, p_2.chromosome[0])
    child_2.append(p_2.chromosome[0])

    return child_1, child_2



def mutation(chromosome):

    idx_1, idx_2 = random.sample(range(1, len(chromosome) - 1), 2)
    
    
    begin = min(idx_1, idx_2)
    end = max(idx_1, idx_2)
    
    chromosome[begin:end+1] = chromosome[begin:end+1][::-1]
    
    return chromosome

def find_best(generation):
    best = generation[0]
    for n in range(1, len(generation)):
        if generation[n].cost < best.cost:
            best = generation[n]

    return best

def find_three_best(generation):
    if not generation:
        return []

    best_three = []
    for indiv in generation:
        if len(best_three) < 3:
            best_three.append(indiv)
        else:
            # Tìm phần tử có cost lớn nhất (tệ nhất) trong best_three hiện tại
            worst_idx = 0
            for i in range(1, len(best_three)):
                if best_three[i].cost > best_three[worst_idx].cost:
                    worst_idx = i

            # Nếu cá thể hiện tại tốt hơn (cost nhỏ hơn) thì thay thế
            if indiv.cost < best_three[worst_idx].cost:
                best_three[worst_idx] = indiv

    return best_three

def create_new_generation(previous_generation, mutation_rate):
    new_generation = list(find_three_best(previous_generation))

    for a in range(0, int((len(previous_generation)-3)/2)):
        parent_1 = selection(previous_generation)
        parent_2 = selection(previous_generation)

        child_1, child_2 = crossover_mix(parent_1, parent_2)
        child_1 = ch.Chromosome(child_1)
        child_2 = ch.Chromosome(child_2)

        if random.random() < mutation_rate:
            mutated = mutation(child_1.chromosome)
            child_1 = ch.Chromosome(mutated)

        new_generation.append(child_1)
        new_generation.append(child_2)

    return new_generation

