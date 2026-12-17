import json
import random

def create_neuro_networks(networks, layers):

    neuro_network_data_base = {
        "network": [],
        "data": []
    }

    for r in range(networks):
        neuro_network = {}
        for f in range(len(layers)):
            layer_number = f

            neuro_network[f"layer_{layer_number}_weights"] = []
            neuro_network[f"layer_{layer_number}_biases"] = []

        for n in range(len(layers)):
            for q in range(layers[f"{n+1}"]["neurons"]):
                neuro_network[f"layer_{n}_weights"].append([random.uniform(-1, 1) for u in range(layers[f"{n+1}"]["inputs"])])
                neuro_network[f"layer_{n}_biases"].append(random.uniform(-1, 1))

        neuro_network_data_base["network"].append("network" + str(r))
        neuro_network_data_base["data"].append(neuro_network)

    with open("data.json", "w") as json_file:
        json.dump(neuro_network_data_base, json_file)
    return True
