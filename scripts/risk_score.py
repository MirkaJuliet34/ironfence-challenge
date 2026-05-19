import duckdb
import pandas as pd

print("Calculando score investigativo...")

con = duckdb.connect(
    "data/ceap.db"
)

resultado = con.execute("""

SELECT

FORNECEDOR,

COUNT(*) AS qtd,

ROUND(
AVG(VALORLIQUIDO),2
) media,

ROUND(
MAX(VALORLIQUIDO),2
) maior,

ROUND(

(
COUNT(*)*0.3
)+
(
AVG(VALORLIQUIDO)/1000
)

,2)

AS score_risco

FROM ceap

GROUP BY 1

HAVING COUNT(*)>=5

ORDER BY score_risco DESC

LIMIT 30

""").fetchdf()


# ==========================
# CLASSIFICAÇÃO
# ==========================

def classificar(score):

    if score >= 100:
        cor = "#ef4444"   # vermelho

    elif score >= 50:
        cor = "#f97316"   # laranja

    elif score >= 20:
        cor = "#f59e0b"   # amarelo

    else:
        cor = "#22c55e"   # verde


    largura = max(
        score/2,
        15
    )


    barra = f"""

    <div style="
        width:90px;
        height:16px;
        background:#ddd;
        border-radius:10px;
        overflow:hidden;
    ">

        <div style="
            width:{largura}px;
            height:100%;
            background:{cor};
        ">
        </div>

    </div>

    """

    return barra


resultado["RISCO"] = (
    resultado["score_risco"]
    .apply(classificar)
)

def explicar(linha):

    motivos=[]

    if linha["qtd"] > 100:
        motivos.append(
            "Alta frequência"
        )

    if linha["media"] > 5000:
        motivos.append(
            "Valor médio elevado"
        )

    if linha["maior"] > 10000:
        motivos.append(
            "Despesa extrema"
        )

    if not motivos:
        motivos.append(
            "Comportamento esperado"
        )

    return " • ".join(motivos)


resultado["MOTIVO"] = (
    resultado.apply(
        explicar,
        axis=1
    )
)

print(resultado)


# ==========================
# EXPORTA CSV
# ==========================

resultado.to_csv(
    "report/risk_score.csv",
    index=False
)

print(
    "\nArquivo criado:"
)

print(
    "report/risk_score.csv"
)