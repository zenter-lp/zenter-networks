# Import the Zenter Networks library
import zenter_networks


# Define the neural network architecture
# Each layer specifies how many inputs and neurons it contains
layers = {
    "1": {"inputs": 3, "neurons": 3},
    "2": {"inputs": 3, "neurons": 4},
    "3": {"inputs": 4, "neurons": 2}
}


# Choose how many neural networks to generate
networks = 10


# Generate the neural networks using the chosen architecture
generated = zenter_networks.create_neuro_networks(
    networks=networks,
    layers=layers
)


# Check whether the networks were generated successfully
if generated:
    print(f"\nSuccessfully generated {networks} networks!")


    # Define the inputs that will be given to each network
    inputs = [0.1, 0.2, 0.3]


    # Loop through every generated neural network
    for i in range(networks):

        # Run the current network using the defined inputs
        outputs = zenter_networks.run_network(
            inputs=inputs,
            network_index=i
        )

        # Display the network's outputs
        print(f"Network {i}: {outputs}")


# Display an error message if generation failed
else:
    print("Network generation failed!")

#the scores for each network in order of the networks name network0, network1 ECT.
fitness_scores = [1,6,2,7,3,8,4,9,5,10]
#amount of new networks produced
population_size = networks
#chance of mutation, 5%
mutation_chance = 0.05
#amount a weight can change, from -0.4 to 0.4
mutation_strength = 0.8

#call the function
bread = zenter_networks.new_gen(fitness_scores, population_size, layers, mutation_chance, mutation_strength)

if bread:
    print("top 2 networks have been bread")