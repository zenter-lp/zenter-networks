# Import the Zenter Networks library
import zenter_networks

# Define the neural network architectur
layers = {
    "1": {"inputs": 3, "neurons": 3},
    "2": {"inputs": 3, "neurons": 4},
    "3": {"inputs": 4, "neurons": 2}
}

# Generate a neural network
generated = zenter_networks.create_neuro_networks(
    networks=1,
    layers=layers
)

# Give the network some inputs
inputs = [0.1, 0.2, 0.3]

# Run the neural network
outputs = zenter_networks.run_network(
    inputs=inputs,
    network_index=0
)

print(outputs)