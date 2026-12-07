import sys

import GeneticAlgorithm as GA
import Chromosome as Ch

import numpy as np
import matplotlib.pyplot as plt


numbers_of_generations = 8000
population_size = 200
mut_rate = 0.4

DEFAULT_DATASET = "training_dataset"
DEFAULT_PATH_PNG = "path.png"
DEFAULT_COST_PNG = "cost.png"


def genetic_algorithm(num_of_generations, pop_size, mutation_rate, data_list):
    new_gen = GA.initialization(data_list, pop_size)

    costs_for_plot = []
    for iteration in range(0, num_of_generations):
        new_gen = GA.create_new_generation(new_gen, mutation_rate)
        print(str(iteration) + ". generation --> " + "cost --> " + str(new_gen[0].cost))
        costs_for_plot.append(GA.find_best(new_gen).cost)
    print(str(new_gen[0].cost))
    return new_gen, costs_for_plot


def draw_cost_generation(y_list, out_file):
    x_list = np.arange(1, len(y_list)+1)

    plt.figure()
    plt.plot(x_list, y_list)
    plt.title("Route Cost through Generations")
    plt.xlabel("Generations")
    plt.ylabel("Cost")
    plt.savefig(out_file)  # save before show(), otherwise the saved image is blank
    plt.show()


def draw_path(solution, out_file):
    x_list = []
    y_list = []

    for m in range(0, len(solution.chromosome)):
        x_list.append(solution.chromosome[m].x)
        y_list.append(solution.chromosome[m].y)

    fig, ax = plt.subplots()
    plt.scatter(x_list, y_list)

    ax.plot(x_list, y_list, '--', lw=2, color='black', ms=10)
    ax.set_xlim(0, 300)
    ax.set_ylim(0, 300)

    plt.savefig(out_file)  # save before show(), otherwise the saved image is blank
    plt.show()


def resolve_files(argv):
    """Return (dataset_file, path_png, cost_png) from command-line args.

    No argument:      training_dataset -> path.png, cost.png
    dataset_name arg: dataset_name.tsp -> dataset_name_path.png, dataset_name_cost.png
    """
    if len(argv) > 1:
        name = argv[1]
        return name + ".tsp", name + "_path.png", name + "_cost.png"
    return DEFAULT_DATASET, DEFAULT_PATH_PNG, DEFAULT_COST_PNG


if __name__ == "__main__":
    dataset, path_png, cost_png = resolve_files(sys.argv)
    nodes = Ch.load_dataset(dataset)

    last_generation, y_axis = genetic_algorithm(
        num_of_generations=numbers_of_generations,
        pop_size=population_size,
        mutation_rate=mut_rate,
        data_list=nodes
    )

    best_solution = GA.find_best(last_generation)
    draw_cost_generation(y_axis, cost_png)
    draw_path(best_solution, path_png)
