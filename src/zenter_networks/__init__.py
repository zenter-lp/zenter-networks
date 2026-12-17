"""
Zenter Networks
A Python neural network and evolution library.
"""

__version__ = "0.1.2"
__author__ = "Luke Porteous"

print(f"""
███████╗███████╗███╗   ██╗████████╗███████╗██████╗
╚══███╔╝██╔════╝████╗  ██║╚══██╔══╝██╔════╝██╔══██╗
  ███╔╝ █████╗  ██╔██╗ ██║   ██║   █████╗  ██████╔╝
 ███╔╝  ██╔══╝  ██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗
███████╗███████╗██║ ╚████║   ██║   ███████╗██║  ██║
╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝

                    NETWORKS
          • NEURAL COMPUTING LIBRARY •
      ------------------------------------
ZENTER NETWORKS v{__version__}
Initialising neural systems...
""")

from .get_from_data_network import run_network
from .save_neuro_networks import create_neuro_networks
from .fitness_scores import new_gen
