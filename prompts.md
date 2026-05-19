# Prompts utilizados no desenvolvimento

Este documento apresenta uma curadoria das interações com IA que tiveram impacto direto no desenvolvimento do desafio técnico. O objetivo não é reproduzir todo o histórico de conversa, mas destacar decisões técnicas, problemas encontrados, hipóteses avaliadas e como as respostas foram utilizadas dentro do processo de desenvolvimento.

As interações abaixo representam momentos em que ferramentas de IA foram usadas para acelerar análise, troubleshooting, estruturação e exploração de alternativas, mantendo a validação e decisão final sob responsabilidade do desenvolvimento.

---

# Interação 1 — Definição da arquitetura inicial

**Ferramenta usada:** ChatGPT (GPT-5)

## O que foi pedido

Interpretar o desafio técnico e propor uma estratégia prática de implementação considerando prazo reduzido, uso de Python e foco em análise investigativa.

## O que foi recebido

Foi sugerida uma arquitetura baseada em etapas independentes:

- ingestão e tratamento dos dados
- análise exploratória
- identificação de padrões
- score investigativo
- visualizações
- geração automática de relatório

## O que foi feito com a resposta

A sugestão foi utilizada como ponto de partida para estruturar o projeto.

Após revisão e adaptação, a solução foi organizada por responsabilidade:

```txt
scripts/
data/
report/
assets/
```

Essa separação facilitou manutenção, depuração, evolução incremental e reduziu acoplamento entre análises.

---

# Interação 2 — Construção do score investigativo

**Ferramenta usada:** ChatGPT (GPT-5)

## O que foi pedido

Propor uma lógica de priorização investigativa considerando frequência de registros, valores financeiros e possíveis comportamentos fora do padrão.

## O que foi recebido

Foi sugerido um score composto baseado em:

- quantidade de registros
- média financeira
- valores extremos
- pesos estatísticos

## O que foi feito com a resposta

A proposta serviu como referência inicial.

Após análise dos dados reais e testes iterativos, a lógica foi adaptada até gerar um mecanismo de priorização mais aderente ao cenário observado.

Foi criado:

```txt
risk_analysis.py
```

Os resultados passaram a alimentar:

- ranking investigativo
- alertas automáticos
- explicações de risco
- indicadores visuais

---

# Interação 3 — Correção estrutural em consultas DuckDB

**Ferramenta usada:** ChatGPT (GPT-5)

## O que foi pedido

Resolver erro:

```python
Binder Error:
Referenced column NOMEPARLAMENTAR not found
```

## O que foi recebido

Foi sugerida uma investigação da estrutura real do banco antes de assumir nomes de colunas.

Durante a validação foi identificado que a estrutura possuía:

```python
PARLAMENTAR
```

e não:

```python
NOMEPARLAMENTAR
```

## O que foi feito com a resposta

A sugestão foi validada diretamente no banco.

Após confirmação da estrutura real, o script foi corrigido:

```txt
network_analysis.py
```

Esse ajuste destravou a etapa de construção da Rede Investigativa.

---

# Interação 4 — Investigação e correção do grafo investigativo

**Ferramenta usada:** ChatGPT (GPT-5)

## O que foi pedido

Resolver erro:

```python
KeyError: NOMEPARLAMENTAR
```

e investigar falhas de renderização do grafo.

## O que foi recebido

Foi levantada a hipótese de inconsistência entre:

- CSV gerado
- estrutura esperada pelo script
- nomes das colunas
- consumo dos dados pelo NetworkX

## O que foi feito com a resposta

Foi realizada revisão manual dos arquivos gerados.

Após validação, o script:

```txt
generate_network_graph.py
```

foi ajustado.

A Rede Investigativa passou a renderizar corretamente no relatório.

---

# Interação 5 — Construção da Linha do Tempo Investigativa

**Ferramenta usada:** ChatGPT (GPT-5)

## O que foi pedido

Criar uma análise temporal para acompanhar evolução dos registros ao longo do período disponível.

## O que foi recebido

Foi sugerido agrupamento temporal utilizando:

```sql
strftime(DATA,'%Y-%m')
```

e utilização do Plotly para visualização.

## O que foi feito com a resposta

A ideia foi utilizada como base e adaptada à estrutura disponível.

Foram criados:

```txt
timeline_analysis.py
generate_timeline_graph.py
```

A timeline passou a integrar o relatório como mecanismo complementar de análise.

---

# Interação 6 — Reestruturação visual do relatório

**Ferramenta usada:** ChatGPT (GPT-5)

## O que foi pedido

Melhorar a apresentação do relatório HTML, que estava funcional, porém visualmente desorganizado.

## O que foi recebido

Foram sugeridos:

- cards
- dashboard inicial
- menu fixo
- agrupamento visual
- iframes independentes para gráficos

## O que foi feito com a resposta

As sugestões serviram como referência inicial.

Após testes locais e ajustes sucessivos foi definida a estrutura final contendo:

- dashboard
- resumo inteligente
- ranking investigativo
- alertas automáticos
- visualizações separadas

A organização final tornou a navegação mais clara.

---

# Interação 7 — Correção de conflito entre CSS e Python

**Ferramenta usada:** ChatGPT (GPT-5)

## O que foi pedido

Resolver erros:

```python
NameError: display
```

e posteriormente:

```python
NameError: width
```

durante geração do relatório.

## O que foi recebido

Foi identificada incompatibilidade entre CSS e strings formatadas:

```python
f""" """
```

Foi sugerido escapar corretamente:

```css
{{
}}
```

## O que foi feito com a resposta

A hipótese foi testada localmente.

Após ajuste das chaves do CSS, o relatório voltou a ser gerado normalmente.

---

# Interação 8 — Organização final do projeto para entrega

**Ferramenta usada:** ChatGPT (GPT-5)

## O que foi pedido

Definir a estrutura final do repositório minimizando risco de quebra entre relatórios e gráficos HTML.

## O que foi recebido

Foi sugerida estrutura simples utilizando:

```txt
report/
   relatorio.html
   grafico_fornecedores.html
   grafico_risco.html
   grafico_timeline.html
   grafico_network.html
```

com caminhos relativos.

## O que foi feito com a resposta

A estrutura foi simplificada e validada localmente.

Isso reduziu complexidade e evitou problemas de navegação entre arquivos HTML.

---

# Uso de IA e curadoria aplicada

Durante o desenvolvimento, ferramentas de IA foram utilizadas como apoio para acelerar investigação técnica, exploração de alternativas, troubleshooting e estruturação inicial de soluções.

As respostas recebidas não foram incorporadas automaticamente. Cada sugestão passou por validação manual, testes locais e revisão crítica antes de integração ao projeto.

Em alguns momentos, sugestões foram parcialmente adaptadas ou descartadas após comparação com os dados reais e com a estrutura efetivamente encontrada.

Exemplos práticos desse processo:

- revisão de nomes reais de colunas no banco antes de alterar consultas;
- ajuste de inconsistências entre CSVs e scripts consumidores;
- reorganização visual do relatório após testes de usabilidade;
- simplificação da estrutura do projeto para reduzir risco operacional;
- validação dos achados antes de transformá-los em conclusões.

A IA foi utilizada como aceleradora do processo de desenvolvimento, enquanto a curadoria, validação e decisões finais permaneceram sob responsabilidade do desenvolvimento.

---

# Observação final

As interações apresentadas acima foram selecionadas por impacto direto na construção da solução.

O objetivo foi utilizar IA como ferramenta de apoio para ampliar velocidade de execução e capacidade exploratória, preservando julgamento técnico e análise crítica ao longo de todo o processo.