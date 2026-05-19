import pandas as pd
import plotly.express as px

print("Gerando gráfico...")

df = pd.read_csv(
    "data/top_fornecedores.csv"
)

fig = px.bar(
    df.head(10),
    x="FORNECEDOR",
    y="qtd",
    title="Top 10 Fornecedores"
)

fig.write_html(
    "report/grafico_fornecedores.html"
)

print("Gráfico criado!")