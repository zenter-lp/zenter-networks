import random
import json

def new_gen(fitness_scores, population_size, layers, mutation_chance, mutation_strength):
    global current_gen_data
    with open("data.json", "r") as json_file:
        neuro_network_data = json.load(json_file)

    current_gen_data = neuro_network_data

    best_paired = list(zip(current_gen_data["network"], fitness_scores))
    best_paired.sort(key=lambda pair: pair[1], reverse=True)
    best_paired = best_paired[:2]

    parent_a = current_gen_data["network"].index(best_paired[0][0])
    parent_b = current_gen_data["network"].index(best_paired[1][0])

    print("Parent A:", parent_a)
    print("Parent B:", parent_b)

    new_gen_data_base = {
        "network": [],
        "data": []
    }

    for r in range(population_size):
        new_gen = {}
        for f in range(len(layers)):
            layer_number = f

            new_gen[f"layer_{layer_number}_weights"] = []
            new_gen[f"layer_{layer_number}_biases"] = []

        for n in range(len(layers)):
            for q in range(layers[f"{n+1}"]["neurons"]):
                parent = random.choice([parent_a, parent_b])
                child_weights = current_gen_data["data"][parent][f"layer_{n}_weights"][q].copy()
                child_biases = current_gen_data["data"][parent][f"layer_{n}_biases"][q]
                for i in range(len(child_weights)):
                    if random.random() < mutation_chance:
                        child_weights[i] += random.uniform((-mutation_strength/2), (mutation_strength/2))
                if random.random() < mutation_chance:
                    child_biases += random.uniform((-mutation_strength/2), (mutation_strength/2))
                new_gen[f"layer_{n}_weights"].append(child_weights)
                new_gen[f"layer_{n}_biases"].append(child_biases)

        new_gen_data_base["network"].append("network" + str(r))
        new_gen_data_base["data"].append(new_gen)

    with open("data.json", "w") as json_file:
        json.dump(new_gen_data_base, json_file)
    return True