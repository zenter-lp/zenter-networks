# Zenter Networks

Zenter Networks is a Python library designed for creating, running and evolving custom neural networks.

It provides tools for generating networks with custom architectures, performing feed-forward calculations, and managing populations of neural networks.

The library also includes neuroevolution capabilities, allowing networks to be bred and improved through techniques such as selection, mutation and crossover.

With flexible layer configurations and automatically generated weights and biases, Zenter Networks provides a foundation for experimenting with artificial intelligence and developing neural-network-based projects.

Built to be lightweight and customisable, Zenter Networks aims to make experimenting with neural networks straightforward while giving developers control over how their networks are structured and evolved.

---

🚧 **Coming Soon:** Backpropagation and gradient-based learning, bringing a new way to train and optimise neural networks.

---

## Features

- Neural network creation
- Feed-forward neural networks
- Customisable network architectures
- Random weight and bias generation
- Multiple neural network generation
- Breeding and evolving neural networks
- And a lot of easter eggs!

## Installation

```bash
pip install zenter-networks
```

## Basic Usage

```python
import zenter_networks

layers = {
    "1": {"inputs": 3, "neurons": 3},
    "2": {"inputs": 3, "neurons": 4},
    "3": {"inputs": 4, "neurons": 2}
}

generated = zenter_networks.create_neuro_networks(
    networks=1,
    layers=layers
)

inputs = [1, 2, 3]

outputs = zenter_networks.run_network(
    inputs=inputs,
    network_index=0
)

print(outputs)
```

## Latest Update

- Small optimisations
- Two additional easter eggs

## Requirements

- Python 3.10 or newer

## Easter Egg Count

**3**

---

## 🏆 Zenter Networks Community Challenge

Have you built something using Zenter Networks?

We are looking for interesting and creative projects built with the Zenter Networks Python library!

### The Challenge

The **first approved submission** will have their project officially featured on:

- The Zenter Networks GitHub repository.
- The Zenter Networks PyPI project page.

The winning project will be showcased with credit to its creator and a link to their project.

### How to Enter

1. Build a working program using Zenter Networks.
2. Make your source code available on GitHub.
3. Submit your project through a GitHub Issue.
4. Include the following information:
   - Your name or GitHub username.
   - A link to your project.
   - A short description of what it does.
   - Confirmation that it uses Zenter Networks.

### Rules

- Your project must genuinely use Zenter Networks.
- Your submission must be your own work, or clearly credit all contributors.
- Your project must include enough information for us to understand and verify it.
- You must give permission for your project to be linked and showcased.
- The first valid and approved submission wins.

### Submit Your Project

**[Submit your project through GitHub Issues](https://github.com/zenter-lp/zenter-networks/issues/new)**

One winner. One featured project. Let's see what you can build!

---

## Developer

Created by **Luke Porteous**.

## Licence

MIT Licence.