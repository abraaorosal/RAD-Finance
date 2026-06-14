import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="RAD Finance",
    page_icon="📈",
    layout="wide",
)

st.title("📈RAD Finance - Dashboard Financeiro com Python")
st.write("Protótipo rápido criado em Python usando Streamlit.")

st.sidebar.header("⚙️Configurações")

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
        "BTC-USD"
    ]
)

periodo = st.sidebar.selectbox(
    "Selecione o período:", 
    ["5d", "1mo", "3mo", "6mo", "1y"],
    index=2
)

intervalo = st.sidebar.selectbox(
    "Selecione o intervalo:",
    ["1d", "1h", "30m", "15m"] if periodo in [
        "5d", "1mo"] else ["1d"],
    index=0
)

@st.cache_data(ttl=300)
def carregar_dados(ticker, periodo, intervalo):
    try:
        return yf.download(
            tickers = ticker,
            period = periodo,
            interval = intervalo,
            auto_adjust = True,
            progress=False,
            timeout=10,
        )
    except Exception as erro:
        st.warning(f"Falha ao acessar o Yahoo Finance: {erro}")
        return pd.DataFrame()
#dados_brutos = carregar_dados(ticker, periodo, intervalo)

#st.subheader("📈Dados Brutos recebidos do Yahoo Finance")
#st.dataframe(dados_brutos.tail())

#st.write("Ativo selecionado:", ticker)
#st.write("Período:", periodo)
#st.write("Intervalo:", intervalo)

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
        "Volume": volume
    })

def tratar_dados(dados):
    if dados is None or dados.empty:
        st.warning("Usando a base demonstrativa porque os dados reais não carregaram.")
        dados = gerar_dados_demo()
    else:
        dados = dados.copy()

        if isinstance(dados.columns, pd.MultiIndex):
            dados.columns = dados.columns.get_level_values(0)

        dados = dados.reset_index()
        primeira_coluna = dados.columns[0]
        dados = dados.rename(columns={primeira_coluna: "Data"})

    colunas_necessarias = ["Data", "Open", "High", "Low", "Close", "Volume"]
    colunas_ausentes = [
        coluna for coluna in colunas_necessarias if coluna not in dados.columns
    ]
    if colunas_ausentes:
        st.warning(
            "Os dados recebidos estão incompletos. Usando a base demonstrativa."
        )
        dados = gerar_dados_demo()

    dados = dados[colunas_necessarias].copy()
    dados["Data"] = pd.to_datetime(dados["Data"], errors="coerce")

    for coluna in ["Open", "High", "Low", "Close", "Volume"]:
        dados[coluna] = pd.to_numeric(dados[coluna], errors="coerce")

    dados = dados.dropna(subset=colunas_necessarias).sort_values("Data")
    dados["Retorno_pct"] = dados["Close"].pct_change() * 100
    dados["MM7"] = dados["Close"].rolling(window=7).mean()
    dados["MM21"] = dados["Close"].rolling(window=21).mean()
    dados["Volatilidade_21"] = dados["Retorno_pct"].rolling(window=21).std()
    dados["Tendencia"] = np.where(
        dados["MM7"] > dados["MM21"], "Alta", "Baixa"
    )

    return dados
    
dados_brutos = carregar_dados(ticker, periodo, intervalo)
dados = tratar_dados(dados_brutos)

def formatar_numero(valor):
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


st.subheader("📌 Indicadores principais")

if len(dados) >= 2:
    ultimo = dados.iloc[-1]
    penultimo = dados.iloc[-2]

    preco_atual = ultimo["Close"]
    preco_anterior = penultimo["Close"]

    variacao_dia = ((preco_atual / preco_anterior) - 1) * 100
    retorno_periodo = ((preco_atual / dados["Close"].iloc[0]) - 1) * 100
    volatilidade_media = dados["Volatilidade_21"].dropna().mean()
    volume_medio = dados["Volume"].tail(20).mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Preço atual",
        formatar_numero(preco_atual),
        f"{variacao_dia:.2f}%"
    )

    col2.metric(
        "Retorno no período",
        f"{retorno_periodo:.2f}%"
    )

    col3.metric(
        "Volatilidade média",
        f"{volatilidade_media:.2f}%"
    )

    col4.metric(
        "Volume médio",
        formatar_numero(volume_medio)
    )
else:
    st.warning("Dados insuficientes para calcular os indicadores.")

#st.subheader("Dados Tratados")
#st.dataframe(dados.tail(20))

st.subheader("📈 Evolução do preço e médias móveis")

fig_linha = px.line(
    dados,
    x = "Data",
    y = ["Close", "MM7", "MM21"],
    title=f"Evolução de preço - {ticker}"
)

fig_linha.update_layout(
    height=450,
    xaxis_title="Data",
    yaxis_title="Preço",
    legend_title="Indicadores"
)

st.plotly_chart(fig_linha,width="stretch")

st.subheader("🕯️Candlestick")

fig_candle = go.Figure(data=[
    go.Candlestick(
        x=dados["Data"],
        open=dados["Open"],
        high=dados["High"],
        low=dados["Low"],
        close=dados["Close"],
        name="Candlestick"
    )
])

fig_candle.update_layout(
    title = f"Gráfico Candlestick - {ticker}",
    height = 500,
    xaxis_title="Data",
    yaxis_title="Preço",
    xaxis_rangeslider_visible=False
)

st.plotly_chart(fig_candle, width="stretch")

st.subheader("📊 Volume negociado")

fig_volume = px.bar(
    dados.tail(80),
    x="Data",
    y="Volume",
    title=f"Volume negociado — {ticker}"
)

fig_volume.update_layout(
    height = 350,
    xaxis_title="Data",
    yaxis_title="Volume",
)

st.plotly_chart(fig_volume, width="stretch")
