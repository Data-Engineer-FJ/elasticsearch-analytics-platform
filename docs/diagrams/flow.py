from graphviz import Digraph

dot = Digraph(
"flow",
format="svg"
)

dot.attr(
rankdir="TB",
fontname="Arial",
fontsize="16"
)

dot.node(
"raw",
"Raw Data\ncustomers.csv\ntransactions.csv",
shape="box",
style="filled",
fillcolor="#BBDEFB"
)

dot.node(
"synthetic",
"Generate Synthetic Data",
shape="box",
style="filled",
fillcolor="#C8E6C9"
)

dot.node(
"transform",
"Transform Data",
shape="box",
style="filled",
fillcolor="#C8E6C9"
)

dot.node(
"processed",
"Processed Data",
shape="box",
style="filled",
fillcolor="#FFF59D"
)

dot.node(
"ingestion",
"Load to Elasticsearch",
shape="box",
style="filled",
fillcolor="#FFCC80"
)

dot.node(
"elastic",
"Elasticsearch",
shape="cylinder",
style="filled",
fillcolor="#FFE082"
)

dot.node(
"dashboard",
"Kibana Dashboards",
shape="box",
style="filled",
fillcolor="#CE93D8"
)

dot.edge("raw", "synthetic")
dot.edge("synthetic", "transform")
dot.edge("transform", "processed")
dot.edge("processed", "ingestion")
dot.edge("ingestion", "elastic")
dot.edge("elastic", "dashboard")

dot.render(
"docs/flow",
cleanup=True
)

print("Flow diagram generated.")
