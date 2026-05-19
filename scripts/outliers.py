import duckdb

print("Abrindo banco")

con=duckdb.connect(
    "data/ceap.db"
)

resultado=con.execute("""

SELECT
    FORNECEDOR,
    AVG(VALORLIQUIDO) media,
    MAX(VALORLIQUIDO) maior,
    COUNT(*) qtd

FROM ceap

WHERE VALORLIQUIDO>0

GROUP BY 1

HAVING COUNT(*)>=5

ORDER BY maior DESC

LIMIT 30

""").fetchdf()

print(resultado)

resultado.to_csv(
    "report/outliers.csv",
    index=False
)

print("\nArquivo criado:")
print("report/outliers.csv")