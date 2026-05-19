import duckdb
import pandas as pd

print("Abrindo banco...")

con = duckdb.connect("data/ceap.db")

print("Buscando pagamentos recorrentes...")

resultado = con.execute("""

SELECT
    FORNECEDOR,
    VALORLIQUIDO,
    COUNT(*) qtd

FROM ceap

WHERE VALORLIQUIDO > 0

GROUP BY
    FORNECEDOR,
    VALORLIQUIDO

HAVING COUNT(*) >= 5

ORDER BY qtd DESC

LIMIT 30

""").fetchdf()

print(resultado)

resultado.to_csv(
    "report/padroes_recorrentes.csv",
    index=False
)

print("\nArquivo criado:")
print("report/padroes_recorrentes.csv")