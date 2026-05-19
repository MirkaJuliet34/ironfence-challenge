import duckdb
import pandas as pd

print(
    "Gerando rede investigativa..."
)

con = duckdb.connect(
    "data/ceap.db"
)

resultado = con.execute("""

SELECT

PARLAMENTAR,

FORNECEDOR,

COUNT(*) as qtd

FROM ceap

GROUP BY
1,2

HAVING COUNT(*) >= 5

ORDER BY qtd DESC

LIMIT 100

""").fetchdf()

print(
    resultado.head()
)

resultado.to_csv(
    "report/network.csv",
    index=False
)

print(
    "\nArquivo criado:"
)

print(
    "report/network.csv"
)