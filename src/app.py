"""
Interface da SoLis — Streamlit.

Paleta escolhida pela psicologia das cores para finanças e acolhimento:
- Verde-azulado (teal) profundo: confiança, estabilidade e crescimento
  financeiro, sem a frieza do azul corporativo nem o alerta do vermelho.
- Verde suave: progresso e "está tudo bem", usado no que já foi guardado.
- Lavanda: calma e acolhimento, a cor do recomeço sem culpa.
- Dourado quente: valor e recompensa, usado com parcimônia nos destaques.
- Fundo creme: descanso visual, menos contraste agressivo que o branco puro.
Nenhum vermelho punitivo em lugar nenhum: erro e alerta usam âmbar suave.

Rodar com: streamlit run src/app.py
"""

from datetime import date, datetime

import streamlit as st

from conversa import conversar
from solis import SoLis, reais

TEAL = "#14655A"
VERDE_SUAVE = "#7FB069"
LAVANDA = "#B88BCB"
DOURADO = "#D9A65B"
CREME = "#FAF6EF"
AMBAR = "#E0A458"

st.set_page_config(page_title="SoLis", page_icon="☀️", layout="centered")
st.markdown(
    f"""
    <style>
    .stApp {{ background-color: {CREME}; }}
    h1, h2, h3 {{ color: {TEAL}; }}
    .cartao {{
        background: white; border-radius: 16px; padding: 18px 20px;
        border-left: 6px solid {TEAL};
        box-shadow: 0 2px 10px rgba(20, 101, 90, 0.08);
        margin-bottom: 12px;
    }}
    .cartao .rotulo {{ color: #6B7B76; font-size: 0.85rem; }}
    .cartao .valor {{ color: {TEAL}; font-size: 1.7rem; font-weight: 700; }}
    .acolhimento {{
        background: linear-gradient(135deg, {LAVANDA}22, {DOURADO}22);
        border-radius: 16px; padding: 16px 20px; margin: 12px 0;
        color: #3D3654;
    }}
    div.stButton > button {{
        background-color: {TEAL}; color: white; border: none;
        border-radius: 999px; padding: 0.6rem 1.4rem; font-weight: 600;
    }}
    div.stButton > button:hover {{ background-color: {VERDE_SUAVE}; color: white; }}
    </style>
    """,
    unsafe_allow_html=True,
)

solis = SoLis()
hoje = date.today()
agora = datetime.now()

st.title("☀️ SoLis")
st.caption("Sol e Luz para o seu dinheiro — sem culpa, sem formulário, sem número inventado.")
st.markdown(
    '<div class="acolhimento">Oi, Marina. Que bom te ver. '
    "Quer registrar algo rapidinho ou só olhar como o mês está?</div>",
    unsafe_allow_html=True,
)

# ----- cartões: a mesma informação, vários formatos -----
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

restantes = solis.vencimentos_restantes(hoje)
if restantes:
    st.subheader("Vencimentos que ainda faltam este mês")
    for vencimento in restantes:
        st.write(f"Dia {vencimento['dia']} — {vencimento['descricao']}: {reais(vencimento['valor'])}")
else:
    st.success("Todos os vencimentos fixos deste mês já passaram. Mês fechado, sem susto.")

# ----- padrão noturno, visual -----
st.subheader("Suas compras por hora do dia")
horas = {}
for transacao in solis.transacoes:
    if transacao["tipo"] == "saida":
        hora = int(transacao["hora"][:2])
        horas[hora] = horas.get(hora, 0) + float(transacao["valor"])
st.bar_chart({"Gasto (R$)": [horas.get(h, 0.0) for h in range(24)]})
st.info(solis.alerta_padrao())

# ----- mecânicas -----
st.subheader("Registro rápido")
st.caption("Do jeito que você falaria: 'almoço 35, farmácia 20'")
registro = st.text_input("O que você gastou?", placeholder="almoço 35, farmácia 20")
if st.button("Registrar"):
    if registro.strip():
        st.success(solis.registrar(registro))
    else:
        st.warning("Fala só o gasto e o valor, do seu jeito.")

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

st.subheader("Como você quer que eu fale com você?")
modo = st.radio("Modo", ["Companheiro", "Coach"], horizontal=True)
if st.button("Trocar modo"):
    st.write(solis.trocar_modo(modo.lower()))

st.subheader("Conversar com a SoLis")
st.caption("Pergunte do seu jeito. Número, só o que está nos seus registros.")
mensagem = st.text_input("Sua mensagem", placeholder="como está meu mês?")
if st.button("Enviar"):
    if mensagem.strip():
        st.write(conversar(solis, mensagem))
    else:
        st.warning("Escreve do seu jeito, uma frase basta.")

st.divider()
st.caption(
    "Protótipo do desafio DIO sobre dados fictícios da Marina. "
    "A SoLis só fala número que está na base; quando não sabe, admite."
)
