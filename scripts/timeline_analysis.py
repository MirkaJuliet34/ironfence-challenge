import duckdb
import pandas as pd

print(
    "Gerando timeline investigativa..."
)

con = duckdb.connect(
    "data/ceap.db"
)

resultado = con.execute("""

SELECT

strftime(
    CAST(DATA as DATE),
    '%Y-%m'
) AS periodo,

COUNT(*) AS qtd

FROM ceap

WHERE DATA IS NOT NULL

GROUP BY 1

ORDER BY 1

""").fetchdf()

print(
    resultado.head()
)

resultado.to_csv(
    "report/timeline.csv",
    index=False
)

print(
    "\nArquivo criado:"
)

print(
    "report/timeline.csv"
)