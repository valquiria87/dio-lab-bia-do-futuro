"""
Interface da SoLis — Streamlit.

Paleta pela psicologia das cores para finanças e acolhimento:
verde-azulado profundo (confiança e crescimento), verde suave
(progresso), lavanda (calma), dourado quente (valor), fundo creme
(descanso visual). Nenhum vermelho punitivo. Tema claro forçado.

Estrutura pensada para cérebro neurodivergente: apresentação acolhedora,
menu de ações claras, visão financeira em três gráficos elegantes e
"Um momento com a SoLis" — uma pergunta reflexiva que muda a cada entrada.

Rodar com: streamlit run src/app.py
"""

import random
from datetime import date, datetime

import streamlit as st

from conversa import conversar
from solis import SoLis, reais

TEAL = "#14655A"
TEAL_ESCURO = "#0E4A41"
VERDE_SUAVE = "#7FB069"
LAVANDA = "#B88BCB"
DOURADO = "#D9A65B"
CREME = "#FAF6EF"
TEXTO = "#26332F"
TEXTO_SUAVE = "#5A6B64"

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
    .stApp {{ background-color: {CREME}; color: {TEXTO}; }}
    .stApp p, .stApp span, .stApp label, .stApp li {{ color: {TEXTO}; }}
    h1, h2, h3 {{ color: {TEAL_ESCURO} !important; }}
    [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {{
        color: {TEXTO_SUAVE} !important;
    }}
    .cartao {{
        background: white; border-radius: 16px; padding: 18px 20px;
        border-left: 6px solid {TEAL};
        box-shadow: 0 2px 10px rgba(20, 101, 90, 0.10);
        margin-bottom: 12px;
    }}
    .cartao .rotulo {{ color: {TEXTO_SUAVE}; font-size: 0.9rem; }}
    .cartao .valor {{ color: {TEAL}; font-size: 1.8rem; font-weight: 700; }}
    .acolhimento {{
        background: linear-gradient(135deg, {LAVANDA}33, {DOURADO}33);
        border-radius: 16px; padding: 18px 22px; margin: 12px 0;
        color: #3D3654; font-size: 1.08rem; line-height: 1.55;
    }}
    .momento {{
        background: linear-gradient(135deg, {TEAL}14, {LAVANDA}26);
        border: 1.5px solid {LAVANDA}66;
        border-radius: 18px; padding: 20px 24px; margin: 16px 0;
        color: #3D3654; font-size: 1.1rem; line-height: 1.6;
    }}
    .momento .titulo {{
        color: {TEAL_ESCURO}; font-weight: 700; font-size: 0.95rem;
        letter-spacing: 0.04em; text-transform: uppercase; margin-bottom: 6px;
    }}
    div.stButton > button {{
        background-color: {TEAL}; color: white !important; border: none;
        border-radius: 999px; padding: 0.6rem 1.4rem; font-weight: 600;
        width: 100%;
    }}
    div.stButton > button:hover {{ background-color: {VERDE_SUAVE}; color: white !important; }}
    .stTextInput input, .stNumberInput input {{
        background-color: white !important; color: {TEXTO} !important;
        border: 1.5px solid {TEAL}55 !important; border-radius: 12px !important;
    }}
    [data-testid="stAlert"] {{ border-radius: 14px; }}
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

# ----- apresentação -----
st.title("☀️ SoLis")
st.markdown(
    '<div class="acolhimento">Oi, eu sou a <b>SoLis</b>. Vamos cuidar do seu dinheiro '
    "sem complicar. Você não precisa resolver tudo hoje — um passo de cada vez, "
    "no seu ritmo, sem culpa.</div>",
    unsafe_allow_html=True,
)

# ----- menu de ações -----
st.subheader("O que vamos fazer hoje?")
acoes = ["Registrar gasto", "Conversar", "Vencimentos", "Minhas Metas", "Visão Financeira"]
colunas = st.columns(len(acoes))
for coluna, acao in zip(colunas, acoes):
    with coluna:
        if st.button(acao):
            st.session_state.acao = acao
acao = st.session_state.acao
st.divider()

# ----- cada ação -----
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
                f'<div class="rotulo">{vencimento["descricao"]}</div></div>',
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
            f'<div class="rotulo">de {reais(meta["valor_necessario"])} · prazo {meta["prazo"]}</div></div>',
            unsafe_allow_html=True,
        )
        st.progress(progresso, text=f"{progresso:.0%} do caminho — no seu ritmo, sem culpa.")

else:  # Visão Financeira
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
            f'<div class="rotulo">de {reais(meta["valor_necessario"])}</div></div>',
            unsafe_allow_html=True,
        )
    st.progress(progresso, text=f"Reserva: {progresso:.0%} do caminho — no seu ritmo, sem culpa.")

    # Gráfico 1: gastos por categoria
    st.markdown("**Para onde o dinheiro foi em dezembro**")
    categorias = {}
    for transacao in solis.transacoes:
        if transacao["tipo"] == "saida":
            categorias[transacao["categoria"]] = (
                categorias.get(transacao["categoria"], 0) + float(transacao["valor"])
            )
    st.bar_chart({"Gasto (R$)": categorias}, color=TEAL, horizontal=True)

    # Gráfico 2: compras online por hora — o padrão noturno
    st.markdown("**Compras online por hora do dia**")
    horas = {}
    for transacao in solis.transacoes:
        if transacao["tipo"] == "saida" and transacao["categoria"] == "compras":
            hora = int(transacao["hora"][:2])
            horas[hora] = horas.get(hora, 0) + float(transacao["valor"])
    st.bar_chart({"Compras online (R$)": [horas.get(h, 0.0) for h in range(24)]}, color=LAVANDA)
    st.info(solis.alerta_padrao())

    # Gráfico 3: saldo ao longo do mês
    st.markdown("**Como o saldo caminhou no mês**")
    saldo_corrente = 0.0
    caminho = []
    for transacao in sorted(solis.transacoes, key=lambda t: (t["data"], t["hora"])):
        valor = float(transacao["valor"])
        saldo_corrente += valor if transacao["tipo"] == "entrada" else -valor
        caminho.append(round(saldo_corrente, 2))
    st.line_chart({"Saldo (R$)": caminho}, color=VERDE_SUAVE)

    st.subheader("Posso comprar isso?")
    valor = st.number_input("Valor da compra (R$)", min_value=0.0, step=10.0, value=320.0)
    col_pausa, col_pergunta = st.columns(2)
    with col_pausa:
        if st.button("⏸️ Botão de Pausa (60s)"):
            st.markdown(
                f'<div class="acolhimento">{solis.pausa(valor, hoje)}</div>',
                unsafe_allow_html=True,
            )
    with col_pergunta:
        if st.button("Perguntar à SoLis"):
            st.write(solis.posso_comprar(valor, hoje, hora=agora.hour))

# ----- um momento com a SoLis -----
st.markdown(
    '<div class="momento"><div class="titulo">Um momento com a SoLis</div>'
    f"{st.session_state.pergunta_do_momento}</div>",
    unsafe_allow_html=True,
)
if st.button("⏸️ Fazer uma pausa consciente"):
    st.markdown(
        f'<div class="acolhimento">{solis.pausa(0.0, hoje)}</div>',
        unsafe_allow_html=True,
    )

st.divider()
st.caption(
    "Protótipo do desafio DIO sobre dados fictícios. "
    "A SoLis só fala número que está na base; quando não sabe, admite."
)
