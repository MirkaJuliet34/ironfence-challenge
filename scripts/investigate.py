import duckdb

print("Abrindo banco...")

con = duckdb.connect("data/ceap.db")

resultado = con.execute("""

SELECT
FORNECEDOR,
SUM(CAST(VALOR AS DOUBLE)) valor_total,
COUNT(*) qtd

FROM ceap

WHERE FORNECEDOR IS NOT NULL

GROUP BY 1

ORDER BY valor_total DESC

LIMIT 20

""").fetchdf()

resultado.to_csv(
    "report/fornecedores_suspeitos.csv",
    index=False
)

print(resultado)

print("\nArquivo criado:")
print("report/fornecedores_suspeitos.csv")