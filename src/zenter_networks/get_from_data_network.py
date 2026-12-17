import json

def run_network(inputs, network_index):

    with open("data.json", "r") as json_file:
        global neuro_network
        neuro_network = json.load(json_file)

    network = neuro_network["data"][network_index]

    ### neuron fuction
    def neuron(inputs, weights, bias):
        output = 0

        for s in range(len(inputs)):
            output += inputs[s] * weights[s]

        output += bias
        # this is called a activation function called ReLU(Rectified Linear Unit)
        if output <= 0:
            output = 0
        return output
    ### neuron fuction

    layer_inputs = inputs

    for n in range(len(network)//2):

        weights = network[f"layer_{n}_weights"]
        biases = network[f"layer_{n}_biases"]

        layer_outputs = []

        for network_index in range(len(weights)):

            layer_outputs.append(neuron(inputs= layer_inputs, weights= weights[network_index], bias= biases[network_index]))

        layer_inputs = layer_outputs
    OUTPUT = layer_outputs
    return OUTPUT