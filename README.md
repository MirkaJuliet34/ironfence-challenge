# IronFence Challenge — CEAP Investigative Analysis

## Objetivo

Projeto desenvolvido para análise investigativa de despesas parlamentares CEAP com foco em identificação de padrões relevantes, recorrências, anomalias estatísticas e mecanismos de priorização investigativa.

A solução utiliza processamento analítico e visualizações para apoiar identificação de possíveis comportamentos relevantes nos dados.

---

## Demonstração em vídeo

Vídeo explicativo do projeto:

[INSERIR LINK DO VÍDEO AQUI]

> Caso o vídeo esteja armazenado no Google Drive, inserir o link compartilhável.

---

## Stack utilizada

Ferramentas utilizadas no processamento, análise e geração dos resultados:

- **Python** → processamento principal e automações
- **DuckDB** → consultas analíticas sobre a base CEAP
- **Pandas** → transformação e manipulação dos dados
- **Plotly** → geração de gráficos interativos
- **NetworkX** → construção da rede investigativa
- **HTML + CSS** → relatório investigativo final

---

## Funcionalidades implementadas

- Dashboard investigativo
- Ranking automático de fornecedores prioritários
- Score investigativo baseado em comportamento
- Identificação de pagamentos recorrentes
- Detecção de outliers estatísticos
- Linha do tempo investigativa
- Rede de relacionamentos
- Alertas automáticos
- Resumo inteligente
- Relatório HTML interativo

---

## Estrutura do projeto

```txt
data/
 └─ arquivos processados e banco DuckDB

scripts/
 └─ análises e geração automática

report/
 ├─ relatorio.html
 ├─ grafico_fornecedores.html
 ├─ grafico_risco.html
 ├─ grafico_timeline.html
 └─ grafico_network.html

requirements.txt
prompts.md
curriculo_nome_completo.pdf
README.md
```

---

## Como executar

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Executar análises

```bash
python scripts/top_fornecedores.py

python scripts/padroes_recorrentes.py

python scripts/outliers.py

python scripts/risk_score.py

python scripts/timeline_analysis.py

python scripts/generate_timeline_graph.py

python scripts/network_analysis.py

python scripts/generate_network_graph.py

python scripts/generate_report.py
```

---

## Resultado

Ao final da execução será gerado:

```txt
report/relatorio.html
```

Abrir no navegador:

```bash
report/relatorio.html
```

O relatório contém:

- dashboard inicial
- ranking investigativo
- resumo inteligente
- alertas automáticos
- tabelas analíticas
- gráficos interativos
- linha do tempo
- rede investigativa

---

## Arquivos entregues

Este repositório contém:

- README.md
- prompts.md
- curriculo_nome_completo.pdf
- relatório investigativo
- código-fonte completo

---

## Observações

Ferramentas de IA foram utilizadas como apoio para exploração, troubleshooting e aceleração do desenvolvimento.

As sugestões recebidas passaram por validação, adaptação e curadoria antes de integração à solução final.

---

## Evoluções futuras

- score investigativo avançado
- resolução automática de entidades
- dashboard em tempo real
- workflow investigativo
- detecção automática de padrões complexos

## Demonstração em vídeo

Vídeo explicativo do desafio contendo:

- construção da solução e decisões técnicas
- processamento e estruturação dos dados
- uso e curadoria de ferramentas de apoio
- principais achados identificados
- interpretação dos resultados
- possíveis evoluções do produto

A gravação está disponível em:

➡️ [Assistir vídeo da apresentação]

(https://drive.google.com/drive/u/0/home)

Caso o GitHub não permita armazenar o arquivo localmente devido ao limite de tamanho, o vídeo foi hospedado externamente conforme orientação do desafio.