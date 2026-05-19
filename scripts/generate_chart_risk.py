import pandas as pd
import plotly.express as px

print("Gerando gráfico de risco...")

df = pd.read_csv(
    "report/risk_score.csv"
)

top = df.head(10)

fig = px.bar(
    top,
    x="score_risco",
    y="FORNECEDOR",
    orientation="h",
    title="Top fornecedores por score investigativo",
    text="score_risco"
)

fig.update_layout(
    height=650
)

fig.write_html(
    "report/grafico_risco.html"
)

print(
    "Arquivo criado: report/grafico_risco.html"
)