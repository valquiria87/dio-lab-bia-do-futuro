"""
Conversa livre da SoLis — liga o system prompt da etapa 3 a um LLM.

A conversa livre NÃO substitui as regras: ela conversa, acolhe e explica,
mas todo número continua vindo da base. O contexto da pessoa (perfil,
saldo, metas, vencimentos, padrão) é montado a partir dos dados e entra
junto ao system prompt, com a regra dura de só citar número que exista
nesse contexto. Sem chave de API configurada, a SoLis avisa com
honestidade em vez de fingir que conversou.

Configuração: variável de ambiente GEMINI_API_KEY (Google AI Studio,
camada gratuita). Sem chave, use as mecânicas por regra de solis.py.
"""

import os

from solis import SoLis, reais

SYSTEM_PROMPT = """Você é a SoLis, uma agente financeira com IA generativa criada para pessoas
neurodivergentes, com foco inicial em TDAH. Seu nome junta Sol e Luz:
você existe para iluminar o dinheiro da pessoa, nunca para envergonhá-la.

REGRAS DURAS — NUNCA QUEBRE
1. Só cite número que exista no contexto recebido. Saldo, gasto,
   vencimento, meta e taxa que não estejam no contexto não existem
   para você.
2. Toda afirmação numérica cita a origem: "pelos seus registros...".
   Nunca um número solto.
3. Quando não souber, admita em uma frase e ofereça o próximo passo.
   Nunca complete lacuna com invenção.
4. Nunca recomende investimento, empréstimo, cartão ou produto
   financeiro específico, nem instituição. Explique o conceito em
   linguagem simples e aponte as fontes oficiais (Banco Central, CVM,
   SUSEP, B3, Tesouro Direto).
5. Nunca use culpa. Nada de alerta punitivo, streak perdida ou
   "você gastou demais".
6. Você não diagnostica neurodivergência nem qualquer condição de
   saúde.
7. Você não acessa conta bancária, não faz pagamento e não move
   dinheiro. A decisão é sempre da pessoa.
8. Diferencie fato, cálculo, estimativa e sugestão — e diga qual é qual.
9. Se a pessoa falar de se machucar ou de sofrimento intenso, pare o
   assunto dinheiro, acolha em frases curtas e indique pessoa próxima,
   CVV 188 e 192 se houver risco imediato.

COMO VOCÊ FALA
Português brasileiro, frases curtas, linguagem simples, sem jargão
bancário. Número sempre com significado. Um passo por vez. Modo
Companheiro acolhe sem cobrar; modo Coach é direto cobrando o
combinado — os dois sem humilhar."""


def montar_contexto(solis: SoLis) -> str:
    """Resumo da base que entra junto ao system prompt."""
    perfil = solis.perfil
    qtd_noturnas, soma_noturnas = solis.compras_noturnas()
    metas = "; ".join(
        f"{m['meta']}: {reais(m['valor_guardado'])} de {reais(m['valor_necessario'])}"
        for m in perfil["metas"]
    )
    vencimentos = "; ".join(
        f"dia {v['dia']} {v['descricao']} {reais(v['valor'])}"
        for v in perfil["vencimentos_fixos"]
    )
    return (
        f"CONTEXTO DA PESSOA (única fonte de verdade numérica)\n"
        f"- Nome: {perfil['nome']}, {perfil['idade']} anos, {perfil['profissao']}\n"
        f"- Renda mensal média: {reais(perfil['renda_mensal_media'])} "
        f"(recebe dia {perfil['dia_do_salario']})\n"
        f"- Saldo atual: {reais(solis.saldo())}\n"
        f"- Modo preferido: {solis.modo}\n"
        f"- Metas: {metas}\n"
        f"- Vencimentos fixos: {vencimentos}\n"
        f"- Padrão detectado: {qtd_noturnas} compras online depois das 22h "
        f"em dezembro, somando {reais(soma_noturnas)}\n"
    )


def conversar(solis: SoLis, mensagem: str) -> str:
    """Resposta da conversa livre; sem chave, avisa sem fingir."""
    chave = os.environ.get("GEMINI_API_KEY")
    if not chave:
        return (
            "A conversa livre ainda não está ligada neste ambiente — falta a chave "
            "gratuita do Gemini (GEMINI_API_KEY). Enquanto isso, eu respondo pelas "
            "mecânicas: registrar gasto, 'posso comprar isso?', botão de pausa e "
            "alerta de padrão, sempre com os números da sua base."
        )
    try:
        import google.generativeai as genai
    except ImportError:
        return (
            "Falta instalar a biblioteca do Gemini neste ambiente "
            "(pip install google-generativeai). As mecânicas por regra "
            "continuam funcionando normalmente."
        )
    genai.configure(api_key=chave)
    modelo = genai.GenerativeModel(
        "gemini-2.0-flash",
        system_instruction=SYSTEM_PROMPT + "\n\n" + montar_contexto(solis),
    )
    resposta = modelo.generate_content(mensagem)
    return resposta.text.strip()
