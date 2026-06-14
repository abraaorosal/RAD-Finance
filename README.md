# RAD Finance: Dashboard Financeiro com Python

Este projeto apresenta a construção de um dashboard financeiro interativo usando Python. A aplicação consulta dados de mercado no Yahoo Finance, trata os dados recebidos, calcula indicadores e apresenta gráficos interativos no navegador.

O objetivo deste guia é permitir que o aluno replique o projeto desde o início e entenda o papel de cada parte do código.

## 1. Resultado do projeto

Ao final, a aplicação permitirá:

- selecionar um ativo financeiro;
- escolher o período e o intervalo dos dados;
- consultar cotações no Yahoo Finance;
- usar dados demonstrativos caso a consulta falhe;
- calcular preço atual, variação, retorno, volatilidade e volume médio;
- visualizar preço e médias móveis;
- visualizar um gráfico candlestick;
- visualizar o volume negociado.

## 2. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do projeto |
| Streamlit | Criação da interface web |
| yfinance | Consulta de dados do Yahoo Finance |
| pandas | Organização e tratamento dos dados |
| NumPy | Cálculos e geração dos dados demonstrativos |
| Plotly | Construção dos gráficos interativos |

## 3. Estrutura do projeto

```text
Aula Extra RAD/
├── app.py
├── README.md
├── requirements.txt
└── .venv/
```

- `app.py`: contém toda a aplicação Streamlit.
- `README.md`: contém este guia.
- `requirements.txt`: lista as bibliotecas necessárias.
- `.venv/`: ambiente virtual criado localmente. Essa pasta não deve ser compartilhada.

## 4. Pré-requisitos

Antes de começar, é necessário ter:

- Python instalado;
- acesso ao terminal;
- conexão com a internet para consultar o Yahoo Finance;
- um navegador atualizado.

Confira a instalação do Python:

```bash
python3 --version
```

No Windows, o comando também pode ser:

```powershell
python --version
```

## 5. Criando o projeto

Crie uma pasta para o projeto e entre nela:

```bash
mkdir "Aula Extra RAD"
cd "Aula Extra RAD"
```

Crie os arquivos principais:

```text
app.py
requirements.txt
README.md
```

## 6. Criando o ambiente virtual

O ambiente virtual mantém as dependências deste projeto separadas das outras instalações do computador.

### macOS ou Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Quando o ambiente estiver ativo, o terminal normalmente exibirá `(.venv)` antes do caminho.

## 7. Instalando as dependências

Adicione ao arquivo `requirements.txt`:

```text
streamlit
yfinance
plotly
```

Instale as bibliotecas:

```bash
pip install -r requirements.txt
```

O `pandas` e o `numpy` são instalados como dependências das bibliotecas utilizadas. Eles também podem ser declarados explicitamente no `requirements.txt` em projetos que precisam controlar suas versões.

## 8. Construção do `app.py`

### 8.1 Importação das bibliotecas

```python
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
```

Cada importação recebe um apelido comum na comunidade Python:

- `st`: componentes do Streamlit;
- `yf`: acesso ao Yahoo Finance;
- `pd`: estruturas e operações do pandas;
- `np`: operações numéricas do NumPy;
- `px`: gráficos rápidos do Plotly Express;
- `go`: gráficos configuráveis do Plotly Graph Objects.

### 8.2 Configuração da página

```python
st.set_page_config(
    page_title="RAD Finance",
    page_icon="📈",
    layout="wide",
)
```

Essa configuração deve aparecer antes dos demais componentes Streamlit.

- `page_title`: texto exibido na aba do navegador;
- `page_icon`: ícone da aba;
- `layout="wide"`: aproveita melhor a largura da tela.

O título e a descrição são criados assim:

```python
st.title("📈RAD Finance - Dashboard Financeiro com Python")
st.write("Protótipo rápido criado em Python usando Streamlit.")
```

### 8.3 Barra lateral e filtros

A barra lateral concentra os controles da aplicação:

```python
st.sidebar.header("⚙️Configurações")
```

O primeiro seletor define o ativo:

```python
ticker = st.sidebar.selectbox(
    "Selecione o ativo",
    [
        "^BVSP",
        "PETR4.SA",
        "VALE3.SA",
        "ITUB4.SA",
        "BBAS3.SA",
        "AAPL",
        "MSFT",
        "BTC-USD",
    ],
)
```

Alguns códigos utilizados:

| Código | Ativo |
|---|---|
| `^BVSP` | Índice Bovespa |
| `PETR4.SA` | Petrobras PN |
| `VALE3.SA` | Vale ON |
| `ITUB4.SA` | Itaú Unibanco PN |
| `BBAS3.SA` | Banco do Brasil ON |
| `AAPL` | Apple |
| `MSFT` | Microsoft |
| `BTC-USD` | Bitcoin em dólar |

O sufixo `.SA` identifica ativos negociados na bolsa brasileira no Yahoo Finance. No Ibovespa, o primeiro caractere é o acento circunflexo ASCII `^`, e não o caractere visualmente parecido `ˆ`.

Os próximos seletores definem período e intervalo:

```python
periodo = st.sidebar.selectbox(
    "Selecione o período:",
    ["5d", "1mo", "3mo", "6mo", "1y"],
    index=2,
)

intervalo = st.sidebar.selectbox(
    "Selecione o intervalo:",
    ["1d", "1h", "30m", "15m"] if periodo in ["5d", "1mo"] else ["1d"],
    index=0,
)
```

Os períodos significam:

- `5d`: cinco dias;
- `1mo`: um mês;
- `3mo`: três meses;
- `6mo`: seis meses;
- `1y`: um ano.

Intervalos intradiários são disponibilizados apenas para períodos curtos. Para períodos maiores, o projeto usa o intervalo diário.

### 8.4 Consulta ao Yahoo Finance

```python
@st.cache_data(ttl=300)
def carregar_dados(ticker, periodo, intervalo):
    try:
        return yf.download(
            tickers=ticker,
            period=periodo,
            interval=intervalo,
            auto_adjust=True,
            progress=False,
            timeout=10,
        )
    except Exception as erro:
        st.warning(f"Falha ao acessar o Yahoo Finance: {erro}")
        return pd.DataFrame()
```

O decorador `@st.cache_data(ttl=300)` guarda o resultado por 300 segundos. Isso evita repetir a mesma requisição a cada atualização visual da página.

Parâmetros importantes:

- `tickers`: ativo escolhido;
- `period`: período solicitado;
- `interval`: frequência das cotações;
- `auto_adjust=True`: ajusta os preços por eventos como dividendos e desdobramentos;
- `progress=False`: oculta a barra de progresso no terminal;
- `timeout=10`: limita o tempo de espera da consulta.

O bloco `try/except` impede que uma indisponibilidade externa derrube toda a aplicação. Em caso de erro, é retornado um DataFrame vazio.

### 8.5 Dados demonstrativos

Quando o Yahoo Finance não responde, a aplicação gera uma base local:

```python
def gerar_dados_demo():
    datas = pd.date_range(end=pd.Timestamp.today(), periods=120, freq="D")
    fechamento = np.cumsum(np.random.normal(0, 1, len(datas))) + 100
    abertura = fechamento + np.random.normal(0, 0.8, len(datas))
    maxima = np.maximum(abertura, fechamento) + np.random.uniform(0, 2, len(datas))
    minima = np.minimum(abertura, fechamento) - np.random.uniform(0, 2, len(datas))
    volume = np.random.randint(500000, 5000000, len(datas))

    return pd.DataFrame({
        "Data": datas,
        "Open": abertura,
        "High": maxima,
        "Low": minima,
        "Close": fechamento,
        "Volume": volume,
    })
```

Essa função cria 120 dias fictícios:

- `fechamento`: passeio aleatório acumulado em torno de 100;
- `abertura`: fechamento acrescido de uma variação aleatória;
- `maxima`: valor acima da abertura e do fechamento;
- `minima`: valor abaixo da abertura e do fechamento;
- `volume`: número inteiro aleatório entre 500 mil e 5 milhões.

Os nomes `Open`, `High`, `Low`, `Close` e `Volume` seguem o padrão OHLCV usado no mercado financeiro.

> Os dados demonstrativos são fictícios e servem apenas para manter o funcionamento didático da interface.

### 8.6 Tratamento dos dados

A função `tratar_dados` padroniza tanto os dados reais quanto os demonstrativos.

Primeiro, verifica se a consulta retornou conteúdo:

```python
if dados is None or dados.empty:
    st.warning("Usando a base demonstrativa porque os dados reais não carregaram.")
    dados = gerar_dados_demo()
```

Quando existem dados reais, uma cópia é criada para evitar alterações inesperadas no objeto original:

```python
dados = dados.copy()
```

O `yfinance` pode devolver colunas em formato `MultiIndex`. O projeto mantém somente o primeiro nível:

```python
if isinstance(dados.columns, pd.MultiIndex):
    dados.columns = dados.columns.get_level_values(0)
```

Depois, o índice de datas vira uma coluna normal chamada `Data`:

```python
dados = dados.reset_index()
primeira_coluna = dados.columns[0]
dados = dados.rename(columns={primeira_coluna: "Data"})
```

As colunas obrigatórias são validadas:

```python
colunas_necessarias = ["Data", "Open", "High", "Low", "Close", "Volume"]
colunas_ausentes = [
    coluna for coluna in colunas_necessarias if coluna not in dados.columns
]
```

Se alguma estiver ausente, a base demonstrativa é utilizada. Depois, datas e números são convertidos para os tipos corretos:

```python
dados["Data"] = pd.to_datetime(dados["Data"], errors="coerce")

for coluna in ["Open", "High", "Low", "Close", "Volume"]:
    dados[coluna] = pd.to_numeric(dados[coluna], errors="coerce")
```

O parâmetro `errors="coerce"` transforma valores inválidos em `NaN`. Em seguida, linhas incompletas são removidas e os registros são ordenados:

```python
dados = dados.dropna(subset=colunas_necessarias).sort_values("Data")
```

### 8.7 Indicadores calculados

#### Retorno percentual

```python
dados["Retorno_pct"] = dados["Close"].pct_change() * 100
```

Fórmula:

```text
retorno = ((preço atual / preço anterior) - 1) × 100
```

#### Média móvel de 7 períodos

```python
dados["MM7"] = dados["Close"].rolling(window=7).mean()
```

Calcula a média dos últimos sete preços de fechamento.

#### Média móvel de 21 períodos

```python
dados["MM21"] = dados["Close"].rolling(window=21).mean()
```

Calcula a média dos últimos 21 preços de fechamento.

#### Volatilidade de 21 períodos

```python
dados["Volatilidade_21"] = dados["Retorno_pct"].rolling(window=21).std()
```

A volatilidade é representada pelo desvio padrão dos retornos recentes. Valores maiores indicam maior dispersão das variações.

#### Tendência simplificada

```python
dados["Tendencia"] = np.where(
    dados["MM7"] > dados["MM21"], "Alta", "Baixa"
)
```

A regra utilizada é didática:

- MM7 acima da MM21: tendência de alta;
- MM7 igual ou abaixo da MM21: tendência de baixa.

Essa regra isolada não deve ser interpretada como recomendação de investimento.

### 8.8 Execução da consulta e do tratamento

```python
dados_brutos = carregar_dados(ticker, periodo, intervalo)
dados = tratar_dados(dados_brutos)
```

O fluxo é:

1. Ler os filtros escolhidos pelo usuário.
2. Consultar o Yahoo Finance.
3. Receber um DataFrame bruto.
4. Validar e limpar o DataFrame.
5. Criar as colunas calculadas.
6. Entregar os dados prontos para os indicadores e gráficos.

### 8.9 Formatação brasileira de números

```python
def formatar_numero(valor):
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
```

O formato inicial do Python usa vírgula para milhar e ponto para decimal. As substituições invertem os separadores:

```text
1234567.89 -> 1,234,567.89 -> 1.234.567,89
```

### 8.10 Indicadores principais

O programa exige pelo menos duas linhas para comparar o preço atual ao anterior:

```python
if len(dados) >= 2:
    ultimo = dados.iloc[-1]
    penultimo = dados.iloc[-2]
```

Os indicadores são calculados assim:

```python
preco_atual = ultimo["Close"]
preco_anterior = penultimo["Close"]

variacao_dia = ((preco_atual / preco_anterior) - 1) * 100
retorno_periodo = ((preco_atual / dados["Close"].iloc[0]) - 1) * 100
volatilidade_media = dados["Volatilidade_21"].dropna().mean()
volume_medio = dados["Volume"].tail(20).mean()
```

Quatro colunas são criadas na interface:

```python
col1, col2, col3, col4 = st.columns(4)
```

Cada `st.metric` mostra um indicador. No preço atual, a variação aparece como delta:

```python
col1.metric(
    "Preço atual",
    formatar_numero(preco_atual),
    f"{variacao_dia:.2f}%",
)
```

### 8.11 Gráfico de preço e médias móveis

```python
fig_linha = px.line(
    dados,
    x="Data",
    y=["Close", "MM7", "MM21"],
    title=f"Evolução de preço - {ticker}",
)
```

Esse gráfico compara:

- preço de fechamento;
- média móvel de 7 períodos;
- média móvel de 21 períodos.

O layout e a exibição são configurados com:

```python
fig_linha.update_layout(
    height=450,
    xaxis_title="Data",
    yaxis_title="Preço",
    legend_title="Indicadores",
)

st.plotly_chart(fig_linha, width="stretch")
```

### 8.12 Gráfico candlestick

```python
fig_candle = go.Figure(data=[
    go.Candlestick(
        x=dados["Data"],
        open=dados["Open"],
        high=dados["High"],
        low=dados["Low"],
        close=dados["Close"],
        name="Candlestick",
    )
])
```

Cada candle representa abertura, máxima, mínima e fechamento de um período. O gráfico é exibido com:

```python
st.plotly_chart(fig_candle, width="stretch")
```

### 8.13 Gráfico de volume

```python
fig_volume = px.bar(
    dados.tail(80),
    x="Data",
    y="Volume",
    title=f"Volume negociado — {ticker}",
)
```

Somente os 80 registros mais recentes são usados para evitar excesso de barras na tela.

## 9. Executando a aplicação

Com o ambiente virtual ativo, execute:

```bash
streamlit run app.py
```

Sem ativar o ambiente virtual, no macOS ou Linux, também é possível usar:

```bash
.venv/bin/streamlit run app.py
```

No Windows:

```powershell
.venv\Scripts\streamlit.exe run app.py
```

O terminal exibirá um endereço semelhante a:

```text
Local URL: http://localhost:8501
```

Abra esse endereço no navegador. O terminal deve permanecer aberto enquanto a aplicação estiver em execução.

Para encerrar o servidor, pressione `Ctrl+C` no terminal.

## 10. Como validar o projeto

### Verificar a sintaxe

```bash
python -m py_compile app.py
```

Se o comando não mostrar mensagens, a sintaxe está válida.

### Confirmar as bibliotecas instaladas

```bash
pip show streamlit yfinance pandas numpy plotly
```

### Atualizar as dependências

```bash
pip install -r requirements.txt
```

## 11. Erros comuns e soluções

### `ERR_CONNECTION_REFUSED`

**Causa:** o navegador tentou acessar `localhost:8501`, mas o Streamlit não estava em execução.

**Solução:**

```bash
streamlit run app.py
```

Mantenha o terminal aberto.

### `ModuleNotFoundError`

Exemplo:

```text
ModuleNotFoundError: No module named 'streamlit'
```

**Causa:** dependência ausente ou ambiente virtual incorreto.

**Solução:**

```bash
pip install -r requirements.txt
```

### `SyntaxError: 'return' outside function`

**Causa:** uma instrução `return` foi escrita fora do bloco indentado de uma função.

Incorreto:

```python
def exemplo():
    return pd.DataFrame()

return pd.DataFrame()
```

Correto:

```python
def exemplo():
    return pd.DataFrame()
```

### `NameError: name 'tratar_dados' is not defined`

**Causa:** o nome usado na chamada é diferente do nome definido na função.

Os nomes devem coincidir:

```python
def tratar_dados(dados):
    return dados

dados = tratar_dados(dados_brutos)
```

### `NameError: name 'abertura' is not defined`

**Causa:** tentativa de usar uma variável antes de atribuir um valor a ela.

No projeto, `abertura` deve ser criada antes de `maxima` e `minima`.

### `AttributeError` com `pd.to.numeric`

O método correto contém sublinhado:

```python
pd.to_numeric(...)
```

### Erro em `upgrade_layout`

O método do Plotly é:

```python
fig.update_layout(...)
```

### Erro no parâmetro `loe`

No candlestick, o parâmetro correto é:

```python
low=dados["Low"]
```

### Yahoo Finance retorna dados vazios

Isso pode acontecer por:

- conexão indisponível;
- ticker incorreto;
- período e intervalo incompatíveis;
- limitação temporária do serviço;
- mercado sem dados para a seleção.

O projeto trata esse caso usando a base demonstrativa.

### `^BVSP` não funciona

Confirme que o primeiro caractere é `^`. O caractere `ˆ`, embora parecido, representa outro símbolo e resulta em ticker inválido.

## 12. Conceitos praticados

Durante o projeto, o aluno pratica:

- criação e ativação de ambiente virtual;
- gerenciamento de dependências;
- funções em Python;
- tratamento de exceções com `try/except`;
- cache de dados;
- consumo de dados externos;
- DataFrames do pandas;
- validação e conversão de tipos;
- tratamento de valores ausentes;
- criação de indicadores financeiros;
- construção de interfaces reativas;
- visualização de dados com Plotly.

## 13. Desafios para evolução

Depois de reproduzir a versão atual, tente implementar:

1. Campo para digitar qualquer ticker.
2. Comparação entre dois ativos.
3. Filtro por intervalo de datas.
4. Exportação dos dados tratados em CSV.
5. Indicadores de máxima e mínima do período.
6. Cálculo de RSI e bandas de Bollinger.
7. Escolha entre tema claro e escuro.
8. Tabela com os últimos registros.
9. Mensagem identificando se os dados são reais ou demonstrativos.
10. Testes automatizados para as funções de tratamento.

## 14. Observações importantes

- Os dados podem apresentar atraso, indisponibilidade ou diferenças em relação a plataformas profissionais.
- A tendência calculada pelas médias móveis é uma simplificação didática.
- A aplicação não oferece recomendação de compra ou venda.
- Os dados demonstrativos são aleatórios e não representam ativos reais.
- Este projeto tem finalidade exclusivamente educacional.

## 15. Resumo do fluxo da aplicação

```text
Usuário escolhe ativo, período e intervalo
                    ↓
       Consulta ao Yahoo Finance
                    ↓
   Dados válidos? ── não ──> Base demonstrativa
          │
         sim
          ↓
 Padronização e limpeza do DataFrame
                    ↓
 Cálculo de retornos, médias e volatilidade
                    ↓
        Indicadores principais
                    ↓
 Gráfico de linha + candlestick + volume
```

Com esse fluxo, a aplicação continua utilizável mesmo quando a fonte externa não responde, e cada etapa possui uma responsabilidade clara.
