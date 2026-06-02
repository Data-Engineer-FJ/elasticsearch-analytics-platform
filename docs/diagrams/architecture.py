from graphviz import Digraph

dot = Digraph(
    "architecture",
    format="svg"
)

dot.attr(
    rankdir="LR",
    bgcolor="white",
    fontname="Arial",
    fontsize="18"
)

# DATA LAYER
with dot.subgraph(name="cluster_data") as c:
    c.attr(
        label="Data Sources",
        style="filled",
        color="#E3F2FD"
    )

    c.node(
        "customers",
        "customers.csv",
        shape="folder",
        style="filled",
        fillcolor="#BBDEFB"
    )

    c.node(
        "transactions",
        "transactions.csv",
        shape="folder",
        style="filled",
        fillcolor="#BBDEFB"
    )

# PROCESSING LAYER
with dot.subgraph(name="cluster_processing") as c:
    c.attr(
        label="Data Processing",
        style="filled",
        color="#E8F5E9"
    )

    c.node(
        "synthetic",
        "Synthetic Data\nGeneration",
        shape="box",
        style="filled",
        fillcolor="#C8E6C9"
    )

    c.node(
        "transform",
        "Data\nTransformation",
        shape="box",
        style="filled",
        fillcolor="#C8E6C9"
    )

# STORAGE LAYER
with dot.subgraph(name="cluster_storage") as c:
    c.attr(
        label="Storage Layer",
        style="filled",
        color="#FFF8E1"
    )

    c.node(
        "elastic",
        "Elasticsearch\nCluster",
        shape="cylinder",
        style="filled",
        fillcolor="#FFE082"
    )

# CONSUMPTION LAYER
with dot.subgraph(name="cluster_consumption") as c:
    c.attr(
        label="Analytics & API",
        style="filled",
        color="#F3E5F5"
    )

    c.node(
        "api",
        "FastAPI\nREST API",
        shape="box",
        style="filled",
        fillcolor="#CE93D8"
    )

    c.node(
        "kibana",
        "Kibana\nDashboards",
        shape="box",
        style="filled",
        fillcolor="#CE93D8"
    )

# RELATIONSHIPS
dot.edge("customers", "synthetic")
dot.edge("transactions", "synthetic")

dot.edge("synthetic", "transform")
dot.edge("transform", "elastic")

dot.edge("elastic", "api")
dot.edge("elastic", "kibana")

# EXPORT
dot.render(
    "docs/architecture",
    cleanup=True
)

print("Architecture diagram generated.")