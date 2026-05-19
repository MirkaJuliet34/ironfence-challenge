import pandas as pd
import networkx as nx
import plotly.graph_objects as go

print("Gerando rede visual...")

df = pd.read_csv(
    "report/network.csv"
)

G = nx.Graph()

for _, row in df.head(25).iterrows():

    parlamentar = row["PARLAMENTAR"]
    fornecedor = row["FORNECEDOR"]

    G.add_edge(
        parlamentar,
        fornecedor,
        weight=row["qtd"]
    )

pos = nx.spring_layout(
    G,
    seed=42,
    k=1.2
)

edge_x=[]
edge_y=[]

for edge in G.edges():

    x0,y0 = pos[edge[0]]
    x1,y1 = pos[edge[1]]

    edge_x += [x0,x1,None]
    edge_y += [y0,y1,None]

edge_trace = go.Scatter(
    x=edge_x,
    y=edge_y,
    mode="lines",
    hoverinfo="none"
)

node_x=[]
node_y=[]
labels=[]

for node in G.nodes():

    x,y=pos[node]

    node_x.append(x)
    node_y.append(y)
    labels.append(node)

node_trace = go.Scatter(

    x=node_x,
    y=node_y,

    mode="markers+text",

    text=labels,
    textposition="top center",

    hoverinfo="text",

    marker=dict(
        size=18
    )

)

fig = go.Figure(

    data=[
        edge_trace,
        node_trace
    ]

)

fig.update_layout(

    title="Rede Investigativa",

    height=650,

    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    ),

    showlegend=False,

    xaxis=dict(
        visible=False
    ),

    yaxis=dict(
        visible=False
    )

)

fig.write_html(
    "report/grafico_network.html"
)

print(
    "Arquivo criado:"
)

print(
    "report/grafico_network.html"
)