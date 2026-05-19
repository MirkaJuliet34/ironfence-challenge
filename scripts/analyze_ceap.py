import duckdb
import pandas as pd
import os

print("Lendo arquivos...")

arquivos = [
    "data/Ano-2023.csv",
    "data/Ano-2024.csv"
]

dfs=[]

colunas = [
"PARLAMENTAR",
"CPF",
"IDECADASTRO",
"NUMCARTEIRA",
"ANO",
"UF",
"PARTIDO",
"CODIGO",
"SUBCOTA",
"DESCRICAO",
"NUMESPECIFICACAO",
"NA1",
"FORNECEDOR",
"NA2",
"DOCUMENTO",
"LOTE",
"DATA",
"VALOR",
"NA3",
"VALORLIQUIDO",
"MES",
"ANO2",
"NA4",
"PASSAGEIRO",
"TRECHO",
"NA5",
"NA6",
"NA7",
"NA8",
"IDDOCUMENTO",
"IDRESSARCIMENTO",
"NA9"
]

for arquivo in arquivos:

    if os.path.exists(arquivo):

        print("Carregando:",arquivo)

        try:

            df = pd.read_csv(
                arquivo,
                sep=";",
                encoding="latin1",
                engine="python",
                on_bad_lines="skip",
                header=None
            )

            df.columns = colunas

            dfs.append(df)

        except Exception as e:

            print("Erro:",e)

if len(dfs)==0:

    print("Nenhum arquivo encontrado")
    exit()

dados=pd.concat(dfs)

print("\nTotal registros:",len(dados))

print("\nNormalizando fornecedor...")

dados["FORNECEDOR"]=(
    dados["FORNECEDOR"]
    .astype(str)
    .str.upper()
)

dados["FORNECEDOR"]=(
    dados["FORNECEDOR"]
    .str.replace(
        r'[^A-Z0-9 ]',
        '',
        regex=True
    )
)

print("\nCriando banco DuckDB")

con=duckdb.connect(
    "data/ceap.db"
)

con.register(
    "dados",
    dados
)

print("\nSalvando tabela no banco...")

con.execute("""
CREATE OR REPLACE TABLE ceap AS
SELECT * FROM dados
""")

resultado=con.execute("""

SELECT
FORNECEDOR,
COUNT(*) qtd

FROM ceap

GROUP BY 1

ORDER BY qtd DESC

LIMIT 20

""").fetchdf()

resultado.to_csv(
    "data/top_fornecedores.csv",
    index=False
)

print("\nGerado:")
print("data/top_fornecedores.csv")