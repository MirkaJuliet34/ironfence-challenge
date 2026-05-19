from datetime import datetime
import pandas as pd

print("Lendo resultados...")

# ==========================
# LENDO ARQUIVOS
# ==========================

top = pd.read_csv(
    "data/top_fornecedores.csv"
)

padroes = pd.read_csv(
    "report/padroes_recorrentes.csv"
)

outliers = pd.read_csv(
    "report/outliers.csv"
)

risk = pd.read_csv(
    "report/risk_score.csv"
)

# ==========================
# MÉTRICAS
# ==========================

total_registros = 5048

total_fornecedores = (
    risk["FORNECEDOR"]
    .nunique()
)

maior_score = (
    risk["score_risco"]
    .max()
)

# ==========================
# DASHBOARD CARDS
# ==========================

cards = f"""

<div class="cards">

<div class="mini-card">
<h3>{total_registros}</h3>
<p>Registros</p>
</div>

<div class="mini-card">
<h3>{total_fornecedores}</h3>
<p>Fornecedores</p>
</div>

<div class="mini-card">
<h3>{maior_score:.0f}</h3>
<p>Maior score</p>
</div>

<div class="mini-card">
<h3>2023-2024</h3>
<p>Período</p>
</div>

</div>

"""

# ==========================
# TABELAS
# ==========================

top_html = top.head(10).to_html(
    index=False,
    classes="tabela"
)

padroes_html = padroes.head(10).to_html(
    index=False,
    classes="tabela"
)

outliers_html = outliers.head(10).to_html(
    index=False,
    classes="tabela"
)

# ==========================
# BARRAS DE RISCO
# ==========================

max_score = risk["score_risco"].max()

def cor_risco(x):

    if x > 100:
        return "#ef4444"

    if x > 50:
        return "#f59e0b"

    return "#22c55e"


risk["RISCO"] = risk["score_risco"].apply(
    lambda x:
    '<div class="barra">'
    f'<div class="preenchimento" '
    f'style="background:{cor_risco(x)}; width:{(x/max_score)*100}%">'
    '</div>'
    '</div>'
)

risk_html = risk.head(10).to_html(
    index=False,
    escape=False,
    classes="tabela"
)

# ==========================
# TOP 5
# ==========================

top5 = risk.head(5)

# ==========================
# ACHADOS AUTOMÁTICOS
# ==========================

achados = ""

principal = risk.iloc[0]

achados += f"""
<li>
🚨 {principal["FORNECEDOR"]}
concentra {principal["qtd"]} registros
e lidera o score investigativo.
</li>
"""

alto_valor = risk.sort_values(
    "media",
    ascending=False
).iloc[0]

achados += f"""
<li>
📈 {alto_valor["FORNECEDOR"]}
possui média de R$
{alto_valor["media"]:.2f}
por transação.
</li>
"""

alto_risco = len(
    risk[
        risk["score_risco"] > 50
    ]
)

achados += f"""
<li>
🔎 Foram encontrados
{alto_risco}
fornecedores classificados
como risco elevado.
</li>
"""

achados_html=f"""

<div class="card">

<h2>
🧠 Achados Automáticos
</h2>

<ul>

{achados}

</ul>

</div>

"""

# ==========================
# RESUMO INTELIGENTE
# ==========================

insights = f"""

<div class="card">

<h2>
🧠 Resumo Inteligente
</h2>

<p>

O fornecedor
<b>{top5.iloc[0]["FORNECEDOR"]}</b>

lidera a análise com score

<b>
{top5.iloc[0]["score_risco"]:.2f}
</b>

</p>

<p>

Foram identificados

<b>
{len(risk[risk["score_risco"]>50])}
</b>

fornecedores classificados
como risco elevado.

</p>

<p>

O maior valor médio encontrado foi:

<b>
R$ {outliers.iloc[0]["media"]:.2f}
</b>

associado ao fornecedor:

<b>
{outliers.iloc[0]["FORNECEDOR"]}
</b>

</p>

<p>

A combinação entre frequência,
recorrência e valores extremos
sugere prioridades para análise.

</p>

</div>

"""

ranking = f"""

<div class="card">

<h2>
🏆 Prioridade Investigativa
</h2>

<ol style="
line-height:2;
font-size:18px;
">

<li>
🥇 {top5.iloc[0]["FORNECEDOR"]}
({top5.iloc[0]["score_risco"]:.2f})
</li>

<li>
🥈 {top5.iloc[1]["FORNECEDOR"]}
({top5.iloc[1]["score_risco"]:.2f})
</li>

<li>
🥉 {top5.iloc[2]["FORNECEDOR"]}
({top5.iloc[2]["score_risco"]:.2f})
</li>

<li>
4º {top5.iloc[3]["FORNECEDOR"]}
({top5.iloc[3]["score_risco"]:.2f})
</li>

<li>
5º {top5.iloc[4]["FORNECEDOR"]}
({top5.iloc[4]["score_risco"]:.2f})
</li>

</ol>

</div>

"""

# ==========================
# EXPLICAÇÃO DOS ALERTAS
# ==========================

explicacoes = ""

for _, linha in top5.iterrows():

    motivos=[]

    if linha["qtd"] > 100:
        motivos.append(
            f"alta frequência ({linha['qtd']} registros)"
        )

    if linha["score_risco"] > 100:
        motivos.append(
            f"score crítico ({linha['score_risco']:.0f})"
        )

    if linha["media"] > 5000:
        motivos.append(
            f"valor médio elevado (R${linha['media']:.0f})"
        )

    if len(motivos)==0:

        motivos.append(
            "necessita monitoramento"
        )

    explicacoes += f"""

    <div class="alerta azul">

    <b>🔎 {linha["FORNECEDOR"]}</b><br>

    {" • ".join(motivos)}

    </div>

    """

# ==========================
# ALERTAS AUTOMÁTICOS
# ==========================

alertas = ""

for _, linha in top5.iterrows():

    if linha["score_risco"] > 100:

        alerta = f"""
        <div class="alerta vermelho">
        🚨 {linha["FORNECEDOR"]}

        possui risco crítico

        ({linha["score_risco"]:.2f})

        </div>
        """

    elif linha["score_risco"] > 50:

        alerta = f"""
        <div class="alerta laranja">

        ⚠️ {linha["FORNECEDOR"]}

        apresenta risco elevado

        ({linha["score_risco"]:.2f})

        </div>
        """

    else:

        alerta = f"""
        <div class="alerta verde">

        ℹ️ {linha["FORNECEDOR"]}

        requer acompanhamento

        </div>
        """

    alertas += alerta


# ==========================
# GRÁFICOS
# ==========================

grafico = """
<div class="grafico-container">

<iframe
src="./grafico_fornecedores.html"
class="grafico-frame">
</iframe>

</div>
"""

grafico_risco = """
<div class="grafico-container">

<iframe
src="./grafico_risco.html"
class="grafico-frame">
</iframe>

</div>
"""

grafico_timeline = """
<div class="grafico-container">

<iframe
src="grafico_timeline.html"
class="grafico-frame">
</iframe>

</div>
"""

grafico_network = """
<div class="grafico-container">

<iframe
src="./grafico_network.html"
class="grafico-frame">
</iframe>

</div>
"""

# ==========================
# CONCLUSÃO
# ==========================


conclusao = """

<h2>Conclusão Investigativa</h2>

<p>
A análise identificou padrões
estatísticos relevantes.
</p>

<ul>

<li>Concentração em determinados fornecedores</li>

<li>Pagamentos recorrentes semelhantes</li>

<li>Valores acima do padrão esperado</li>

<li>Possíveis falsos positivos administrativos</li>

</ul>

<p>

Os resultados não representam
prova de irregularidade.

Funcionam como mecanismo
de priorização investigativa.

</p>

<p>

Evoluções futuras:

</p>

<ul>

<li>Score composto avançado</li>

<li>Resolução automática de entidades</li>

<li>Workflow investigativo</li>

<li>Dashboard em tempo real</li>

</ul>

"""

# ==========================
# HTML
# ==========================

html = f"""

<html>

<head>

<title>
Relatório CEAP
</title>

<style>

html {{
scroll-behavior:smooth;
}}

body {{

font-family:Arial,sans-serif;
padding:40px;
background:#edf2f7;
max-width:1200px;
margin:auto;

}}

.menu{{

position:sticky;
top:10px;
background:white;
padding:15px;
margin-bottom:25px;
border-radius:12px;

display:flex;
gap:20px;

flex-wrap:wrap;

box-shadow:
0 4px 12px rgba(0,0,0,.08);

z-index:999;

}}

.menu a{{

text-decoration:none;
font-weight:bold;
color:#2563eb;

}}

.cards{{

display:flex;
gap:20px;
margin-bottom:25px;
flex-wrap:wrap;

}}

.mini-card{{

background:white;
padding:20px;
border-radius:12px;
flex:1;
min-width:180px;
text-align:center;

box-shadow:
0 4px 12px rgba(0,0,0,.08);

}}

.mini-card h3{{

font-size:32px;
margin:0;
color:#2563eb;

}}

.card {{

background:white;
padding:25px;
margin-bottom:25px;
border-radius:16px;

box-shadow:
0 4px 12px rgba(0,0,0,.08);

}}

.alerta{{

padding:15px;
border-radius:12px;
margin-bottom:12px;
font-weight:bold;
color:white;
background:#dbeafe;
border-left:6px solid #2563eb;
color:#1e293b;
font-weight:normal;

}}

.vermelho{{background:#dc2626;}}
.laranja{{background:#f59e0b;}}
.verde{{background:#16a34a;}}

.grafico-container{{

width:100%;
overflow:hidden;
padding:10px;

}}

.grafico-frame{{

width:100%;
height:500px;
border:none;
border-radius:12px;
background:white;

}}

.table-container{{

overflow-x:auto;

}}

table{{

width:100%;
border-collapse:collapse;

}}

th{{

background:#2563eb;
color:white;
padding:12px;

}}

td{{

padding:10px;
border-bottom:1px solid #ddd;

}}

tr:nth-child(even){{
background:#f8fafc;
}}

.barra{{

background:#ddd;
height:12px;
border-radius:50px;
overflow:hidden;

}}

.preenchimento{{

height:100%;

}}

.footer{{

text-align:center;
padding:20px;
color:#666;

}}

</style>

</head>

<body>

<div class="menu">

<a href="#objetivo">Objetivo</a>
<a href="#fornecedores">Fornecedores</a>
<a href="#padroes">Recorrência</a>
<a href="#outliers">Outliers</a>
<a href="#risco">Risco</a>
<a href="#graficos">Gráficos</a>
<a href="#conclusao">Conclusão</a>

</div>

<h1>
Relatório Investigativo CEAP
</h1>

<p>
Gerado em:
{datetime.now()}
</p>

{cards}

{ranking}

{insights}

{achados_html}

<div class="card">

<h2>
Explicação automática dos riscos
</h2>

{explicacoes}

</div>

<div class="card">

<h2>
🚨 Alertas Automáticos
</h2>

{alertas}

</div>

<div class="card" id="objetivo">

<h2>Objetivo</h2>

<p>

Identificar padrões relevantes
em despesas parlamentares.

</p>

</div>

<div class="card" id="fornecedores">

<h2>Top fornecedores</h2>

<div class="table-container">
{top_html}
</div>

</div>

<div class="card" id="padroes">

<h2>Pagamentos recorrentes</h2>

<div class="table-container">
{padroes_html}
</div>

</div>

<div class="card" id="outliers">

<h2>Outliers</h2>

<div class="table-container">
{outliers_html}
</div>

</div>

<div class="card" id="risco">

<h2>Risco Investigativo</h2>

<p>
Priorização baseada em score composto.
</p>

<div class="table-container">
{risk_html}
</div>

</div>

<div class="card" id="graficos">

<h2>Visualização Investigativa</h2>

{grafico}

</div>

<div class="card">

<h2>Mapa de Risco Investigativo</h2>

{grafico_risco}

</div>

<div class="card">

<h2>
Linha do Tempo Investigativa
</h2>

<p>
Evolução temporal dos registros identificados.
</p>

{grafico_timeline}

</div>


<div class="card">

<h2>
Rede Investigativa
</h2>

<p>
Conexões entre parlamentares e fornecedores.
</p>

{grafico_network}

</div>


<div class="card" id="conclusao">

{conclusao}

</div>

<div class="footer">

Projeto investigativo CEAP • IronFence Challenge

</div>

</body>
</html>
"""

with open(
    "report/relatorio.html",
    "w",
    encoding="utf8"
) as f:

    f.write(html)

print("\nRelatório atualizado:")
print("report/relatorio.html")