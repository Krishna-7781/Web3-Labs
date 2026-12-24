import networkx as nx
import matplotlib.pyplot as plt

print("Libraries imported successfully")

# Create Centralized Network
centralized = nx.star_graph(5)

# Display Network
plt.figure(figsize=(6, 4))
pos = nx.spring_layout(centralized, seed=42)
nx.draw(
    centralized,
    pos,
    with_labels=True,
    node_color="skyblue",
    node_size=1200
)
plt.title("Centralized Network")
plt.show()

# Copy the centralized network
failure_network = centralized.copy()

# Remove central server
failure_network.remove_node(0)

# Display network after failure
plt.figure(figsize=(6, 4))
nx.draw(
    failure_network,
    with_labels=True,
    node_color="orange",
    node_size=1200
)
plt.title("Centralized Network - Server Failure")
plt.savefig("2 - Centralized Network Failure.png")
plt.show()

print("Connected:", nx.is_connected(failure_network))

# Create Decentralized Network
decentralized = nx.Graph()
decentralized.add_edges_from([
    (0, 1),
    (1, 2),
    (2, 3),
    (3, 4),
    (4, 5),
    (5, 0),
    (0, 3),
    (1, 4)
])

# Display Network
plt.figure(figsize=(6, 4))
pos = nx.spring_layout(decentralized, seed=42)
nx.draw(
    decentralized,
    pos,
    with_labels=True,
    node_color="lightgreen",
    node_size=1200
)
plt.title("Decentralized Network")
plt.savefig("3 - Decentralized Network.png")
plt.show()

# Copy the decentralized network
failure_network = decentralized.copy()

# Remove one node
failure_network.remove_node(0)

# Display network
plt.figure(figsize=(6, 4))
nx.draw(
    failure_network,
    with_labels=True,
    node_color="orange",
    node_size=1200
)
plt.title("Decentralized Network - Node Failure")
plt.savefig("4 - Decentralized Network Failure.png")
plt.show()

print("Connected:", nx.is_connected(failure_network))

# Create Distributed Network
distributed = nx.erdos_renyi_graph(8, 0.4, seed=42)

# Display Network
plt.figure(figsize=(6, 4))
pos = nx.spring_layout(distributed, seed=42)
nx.draw(
    distributed,
    pos,
    with_labels=True,
    node_color="plum",
    node_size=1200
)
plt.title("Distributed Network")
plt.savefig("5 - Distributed Network.png")
plt.show()

# Copy distributed network
failure_network = distributed.copy()

# Remove one node
failure_network.remove_node(0)

# Display network
plt.figure(figsize=(6, 4))
nx.draw(
    failure_network,
    with_labels=True,
    node_color="orange",
    node_size=1200
)
plt.title("Distributed Network - Node Failure")
plt.savefig("6 - Distributed Network Failure.png")
plt.show()

print("Connected:", nx.is_connected(failure_network))
print("Remaining Nodes:", failure_network.number_of_nodes())

networks = {
    "Centralized": centralized,
    "Decentralized": decentralized,
    "Distributed": distributed
}

for name, graph in networks.items():
    print("\n", name, "Network")
    print("-------------------------")
    print("Number of Nodes:",
          graph.number_of_nodes())
    print("Number of Connections:",
          graph.number_of_edges())
    print("Network Connected:",
          nx.is_connected(graph))
    print("Average Degree:",
          round(sum(dict(graph.degree()).values()) /
                graph.number_of_nodes(), 2))

# Observation Table

# Libraries imported successfully
# Connected: False
# Connected: True
# Connected: True
# Remaining Nodes: 7

#  Centralized Network
# -------------------------
# Number of Nodes: 6
# Number of Connections: 5
# Network Connected: True
# Average Degree: 1.67

#  Decentralized Network
# -------------------------
# Number of Nodes: 6
# Number of Connections: 8
# Network Connected: True
# Average Degree: 2.67

#  Distributed Network
# -------------------------
# Number of Nodes: 8
# Number of Connections: 15
# Network Connected: True
# Average Degree: 3.75