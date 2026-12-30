"""
Interface da SoLis — Streamlit.

Design: moderno, acolhedor e inteligente. Para pessoas com TDAH que são
extremamente inteligentes e detalhistas — nada de visual infantil ou
clínico. Acolhimento aqui é respeito cognitivo: hierarquia clara,
tipografia elegante, densidade de informação adulta e a mesma
informação em vários formatos, porque detalhe é força, não defeito.

Paleta: verde-azulado profundo (confiança financeira), grafite quente
(texto), lavanda contida (calma), dourado mínimo (valor), fundo
off-white. Sem vermelho punitivo. Tema claro forçado.

Rodar com: streamlit run src/app.py
"""

import random
from datetime import date, datetime

import streamlit as st

from conversa import conversar
from solis import SoLis, reais

TEAL = "#0F5B50"
TEAL_VIVO = "#17806E"
GRAFITE = "#232B28"
CINZA = "#66736D"
LAVANDA = "#9B7EB8"
DOURADO = "#C49A4C"
FUNDO = "#F7F5F0"
LINHA = "#E4DFD3"

PERGUNTAS_DO_MOMENTO = [
    "Está pensando em fazer uma compra? Podemos refletir juntas antes de decidir — uma pausa consciente.",
    "Como você está se sentindo com o seu dinheiro hoje, de verdade?",
    "Teve algum gasto hoje que ainda não foi registrado? A gente registra em 5 segundos.",
    "Qual vencimento está ocupando a sua cabeça? Vamos olhar para ele juntas.",
    "O que você guardou este mês, mesmo que pouco? Isso também conta.",
    "Tem alguma compra de ontem que você quer repensar sem culpa?",
    "Se o dinheiro de hoje pudesse te dar uma coisa boa, o que seria?",
    "Quer só olhar o mês, sem decidir nada? Olhar também é cuidar.",
]

st.set_page_config(page_title="SoLis", page_icon="☀️", layout="centered")
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;500;600;700&display=swap');
    .stApp {{ background-color: {FUNDO}; color: {GRAFITE}; font-family: 'Inter', sans-serif; }}
    .stApp p, .stApp span, .stApp label, .stApp li {{ color: {GRAFITE}; }}
    h1 {{ font-family: 'Fraunces', serif !important; color: {TEAL} !important;
          font-size: 2.6rem !important; letter-spacing: -0.01em; }}
    h2, h3 {{ color: {TEAL} !important; font-weight: 600 !important; }}
    [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {{
        color: {CINZA} !important;
    }}
    .apresentacao {{
        border-left: 3px solid {DOURADO}; padding: 6px 0 6px 20px; margin: 14px 0 22px 0;
        font-size: 1.12rem; line-height: 1.65; color: {GRAFITE};
    }}
    .cartao {{
        background: white; border: 1px solid {LINHA}; border-radius: 14px;
        padding: 18px 20px; margin-bottom: 12px;
    }}
    .cartao .rotulo {{
        color: {CINZA}; font-size: 0.78rem; font-weight: 600;
        letter-spacing: 0.08em; text-transform: uppercase;
    }}
    .cartao .valor {{ color: {TEAL}; font-size: 1.9rem; font-weight: 700; margin-top: 2px; }}
    .cartao .detalhe {{ color: {CINZA}; font-size: 0.9rem; }}
    .momento {{
        background: white; border: 1px solid {LINHA};
        border-left: 3px solid {LAVANDA};
        border-radius: 14px; padding: 20px 24px; margin: 18px 0;
        font-size: 1.08rem; line-height: 1.65; color: {GRAFITE};
    }}
    .momento .titulo {{
        color: {LAVANDA}; font-weight: 700; font-size: 0.78rem;
        letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 8px;
    }}
    div.stButton > button {{
        background-color: white; color: {TEAL} !important;
        border: 1.5px solid {TEAL}66; border-radius: 999px;
        padding: 0.55rem 1.1rem; font-weight: 600; width: 100%;
        transition: all 0.15s ease;
    }}
    div.stButton > button:hover {{
        background-color: {TEAL}; color: white !important; border-color: {TEAL};
    }}
    .stTextInput input, .stNumberInput input {{
        background-color: white !important; color: {GRAFITE} !important;
        border: 1.5px solid {LINHA} !important; border-radius: 10px !important;
    }}
    [data-testid="stAlert"] {{ border-radius: 12px; }}
    </style>
    """,
    unsafe_allow_html=True,
)

solis = SoLis()
hoje = date.today()
agora = datetime.now()

if "pergunta_do_momento" not in st.session_state:
    st.session_state.pergunta_do_momento = random.choice(PERGUNTAS_DO_MOMENTO)
if "acao" not in st.session_state:
    st.session_state.acao = "Visão Financeira"

st.title("SoLis")
st.markdown(
    '<div class="apresentacao">Oi, eu sou a <b>SoLis</b>. Vamos cuidar do seu dinheiro '
    "sem complicar. Você não precisa resolver tudo hoje — um passo de cada vez, "
    "no seu ritmo, sem culpa.</div>",
    unsafe_allow_html=True,
)

st.subheader("O que vamos fazer hoje?")
acoes = ["Registrar gasto", "Conversar", "Vencimentos", "Minhas Metas", "Visão Financeira"]
colunas = st.columns(len(acoes))
for coluna, acao in zip(colunas, acoes):
    with coluna:
        if st.button(acao):
            st.session_state.acao = acao
acao = st.session_state.acao
st.divider()

if acao == "Registrar gasto":
    st.subheader("Registrar gasto")
    st.caption("Do jeito que você falaria: 'almoço 35, farmácia 20'. Cinco segundos e pronto.")
    registro = st.text_input("O que você gastou?", placeholder="almoço 35, farmácia 20")
    if st.button("Registrar"):
        if registro.strip():
            st.success(solis.registrar(registro))
        else:
            st.warning("Fala só o gasto e o valor, do seu jeito.")

elif acao == "Conversar":
    st.subheader("Conversar com a SoLis")
    st.caption("Pergunte do seu jeito. Número, só o que está nos seus registros.")
    mensagem = st.text_input("Sua mensagem", placeholder="como está meu mês?")
    if st.button("Enviar"):
        if mensagem.strip():
            st.write(conversar(solis, mensagem))
        else:
            st.warning("Escreve do seu jeito, uma frase basta.")
    st.caption("Como você quer que eu fale com você?")
    modo = st.radio("Modo", ["Companheiro", "Coach"], horizontal=True)
    if st.button("Trocar modo"):
        st.write(solis.trocar_modo(modo.lower()))

elif acao == "Vencimentos":
    st.subheader("Vencimentos")
    restantes = solis.vencimentos_restantes(hoje)
    if restantes:
        st.write("Ainda faltam este mês, sem susto:")
        for vencimento in restantes:
            st.markdown(
                f'<div class="cartao"><div class="rotulo">Dia {vencimento["dia"]}</div>'
                f'<div class="valor">{reais(vencimento["valor"])}</div>'
                f'<div class="detalhe">{vencimento["descricao"]}</div></div>',
                unsafe_allow_html=True,
            )
    else:
        st.success("Todos os vencimentos fixos deste mês já passaram. Mês fechado, sem susto.")
    st.caption("Eu te lembro antes, com calma. Lembrar é o meu trabalho, não o seu.")

elif acao == "Minhas Metas":
    st.subheader("Minhas Metas")
    for meta in solis.perfil["metas"]:
        progresso = meta["valor_guardado"] / meta["valor_necessario"]
        st.markdown(
            f'<div class="cartao"><div class="rotulo">{meta["meta"]}</div>'
            f'<div class="valor">{reais(meta["valor_guardado"])}</div>'
            f'<div class="detalhe">de {reais(meta["valor_necessario"])} · prazo {meta["prazo"]}</div></div>',
            unsafe_allow_html=True,
        )
        st.progress(progresso, text=f"{progresso:.0%} do caminho — no seu ritmo, sem culpa.")

else:
    st.subheader("Sua Visão Financeira")
    meta = solis.perfil["metas"][0]
    progresso = meta["valor_guardado"] / meta["valor_necessario"]
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            f'<div class="cartao"><div class="rotulo">Saldo atual</div>'
            f'<div class="valor">{reais(solis.saldo())}</div></div>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f'<div class="cartao"><div class="rotulo">{meta["meta"]}</div>'
            f'<div class="valor">{reais(meta["valor_guardado"])}</div>'
            f'<div class="detalhe">de {reais(meta["valor_necessario"])}</div></div>',
            unsafe_allow_html=True,
        )
    st.progress(progresso, text=f"Reserva: {progresso:.0%} do caminho — no seu ritmo, sem culpa.")

    st.markdown("**Para onde o dinheiro foi em dezembro**")
    categorias = {}
    for transacao in solis.transacoes:
        if transacao["tipo"] == "saida":
            categorias[transacao["categoria"]] = (
                categorias.get(transacao["categoria"], 0) + float(transacao["valor"])
            )
    st.bar_chart({"Gasto (R$)": categorias}, color=TEAL, horizontal=True)

    st.markdown("**Compras online por hora do dia**")
    horas = {}
    for transacao in solis.transacoes:
        if transacao["tipo"] == "saida" and transacao["categoria"] == "compras":
            hora = int(transacao["hora"][:2])
            horas[hora] = horas.get(hora, 0) + float(transacao["valor"])
    st.bar_chart({"Compras online (R$)": [horas.get(h, 0.0) for h in range(24)]}, color=LAVANDA)
    st.info(solis.alerta_padrao())

    st.markdown("**Como o saldo caminhou no mês**")
    saldo_corrente = 0.0
    caminho = []
    for transacao in sorted(solis.transacoes, key=lambda t: (t["data"], t["hora"])):
        valor = float(transacao["valor"])
        saldo_corrente += valor if transacao["tipo"] == "entrada" else -valor
        caminho.append(round(saldo_corrente, 2))
    st.line_chart({"Saldo (R$)": caminho}, color=TEAL_VIVO)

    st.subheader("Posso comprar isso?")
    valor = st.number_input("Valor da compra (R$)", min_value=0.0, step=10.0, value=320.0)
    col_pausa, col_pergunta = st.columns(2)
    with col_pausa:
        if st.button("Botão de Pausa (60s)"):
            st.info(solis.pausa(valor, hoje))
    with col_pergunta:
        if st.button("Perguntar à SoLis"):
            st.write(solis.posso_comprar(valor, hoje, hora=agora.hour))

st.markdown(
    '<div class="momento"><div class="titulo">Um momento com a SoLis</div>'
    f"{st.session_state.pergunta_do_momento}</div>",
    unsafe_allow_html=True,
)
if st.button("Fazer uma pausa consciente"):
    st.info(solis.pausa(0.0, hoje))

st.divider()
st.caption(
    "Protótipo do desafio DIO sobre dados fictícios. "
    "A SoLis só fala número que está na base; quando não sabe, admite."
)
