import pandas as pd
import plotly.express as px

print(
    "Gerando gráfico temporal..."
)

df = pd.read_csv(
    "report/timeline.csv"
)

fig = px.line(
    df,
    x="periodo",
    y="qtd",
    markers=True,
    title="Linha do tempo investigativa"
)

fig.update_layout(
    height=500
)

fig.write_html(
    "report/grafico_timeline.html"
)

print(
    "Arquivo criado:"
)

print(
    "report/grafico_timeline.html"
)