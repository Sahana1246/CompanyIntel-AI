
import networkx as nx
import plotly.graph_objects as go

def create_network(df):

    graph = nx.Graph()
    graph.add_node("Microsoft")

    for _, row in df.iterrows():
        graph.add_edge(
            "Microsoft",
            row["Organization"]
        )

    pos = nx.circular_layout(graph)
    pos["Microsoft"] = [0, 0]

    edge_x = []
    edge_y = []

    for source, target in graph.edges():
        x0, y0 = pos[source]
        x1, y1 = pos[target]

        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])

    edges = go.Scatter(
        x=edge_x,
        y=edge_y,
        mode="lines",
        line=dict(width=2, color="#64748b"),
        hoverinfo="none"
    )

    nodes = list(graph.nodes())

    node_trace = go.Scatter(
        x=[pos[node][0] for node in nodes],
        y=[pos[node][1] for node in nodes],
        mode="markers+text",
        text=nodes,
        textposition="top center",
        textfont=dict(color="white", size=12),
        marker=dict(
            size=[
                45 if n == "Microsoft" else 25
                for n in nodes
            ],
            color=[
                "#38bdf8" if n == "Microsoft"
                else "#818cf8"
                for n in nodes
            ]
        ),
        hoverinfo="text"
    )

    fig = go.Figure(data=[edges, node_trace])

    fig.update_layout(
        template="plotly_dark",
        showlegend=False,
        height=550,
        paper_bgcolor="#0b1120",
        plot_bgcolor="#0b1120",
        margin=dict(l=30, r=30, t=40, b=30),
        xaxis=dict(visible=False),
        yaxis=dict(visible=False)
    )

    return fig