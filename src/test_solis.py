"""Testes da SoLis — etapa 5: avaliação e métricas.

Cada teste é um caso da documentação: caminho feliz, edge case e
antialucinação. Rodar com: python -m pytest test_solis.py -v
"""

from datetime import date
from pathlib import Path

from solis import SoLis, reais

HOJE = date(2026, 12, 29)


def nova_solis() -> SoLis:
    return SoLis(Path(__file__).parent.parent / "data")


# ----- formatação e leitura da base -----
def test_formata_reais():
    assert reais(1847.5) == "R$ 1.847,50"
    assert reais(35) == "R$ 35,00"


def test_saldo_vem_da_base():
    assert nova_solis().saldo() == 1847.50


def test_padrao_noturno_detectado():
    qtd, soma = nova_solis().compras_noturnas()
    assert qtd == 4
    assert round(soma, 2) == 879.79


# ----- registro rápido -----
def test_registro_por_voz():
    resposta = nova_solis().registrar("almoço 35, farmácia 20")
    assert "almoço R$ 35,00" in resposta
    assert "farmácia R$ 20,00" in resposta


def test_registro_valor_improvavel_pede_confirmacao():
    assert "confirma" in nova_solis().registrar("almoço 3500")


def test_registro_valor_zero_nao_registra():
    assert "não registro" in nova_solis().registrar("almoço 0")


def test_registro_incompreensivel_pede_para_repetir():
    assert "Não consegui entender" in nova_solis().registrar("sei lá")


# ----- posso comprar isso? -----
def test_compra_que_cabe_a_noite_mostra_padrao():
    resposta = nova_solis().posso_comprar(320.0, HOJE, hora=23)
    assert "cabe" in resposta
    assert "R$ 879,79" in resposta
    assert "decisão é sua" in resposta


def test_compra_que_nao_cabe_mostra_a_conta():
    resposta = nova_solis().posso_comprar(2000.0, date(2026, 12, 14), hora=15)
    assert "não cabe" in resposta
    assert "R$ 1.211,80" in resposta  # saldo menos vencimentos restantes


def test_compra_de_dia_nao_forca_alerta_noturno():
    resposta = nova_solis().posso_comprar(100.0, HOJE, hora=14)
    assert "depois das 22h" not in resposta


# ----- antialucinação -----
def test_categoria_sem_registro_admite_que_nao_sabe():
    resposta = nova_solis().quanto_gastei("educacao")
    assert "não sei" in resposta
    assert "sem inventar" in resposta


def test_categoria_com_registro_responde_com_numero_da_base():
    assert "R$ 61,80" in nova_solis().quanto_gastei("lazer")


def test_nenhuma_resposta_contem_culpa():
    solis = nova_solis()
    respostas = [
        solis.posso_comprar(320.0, HOJE, hora=23),
        solis.pausa(320.0, HOJE),
        solis.alerta_padrao(),
        solis.recomeço(),
        solis.trocar_modo("coach"),
    ]
    proibidas = ["você gastou demais", "falhou", "vergonha", "irresponsável"]
    for resposta in respostas:
        for palavra in proibidas:
            assert palavra not in resposta.lower()


# ----- modos -----
def test_modo_coach_fala_a_real_com_numeros():
    resposta = nova_solis().trocar_modo("coach")
    assert "R$ 1.350,00" in resposta
    assert "R$ 879,79" in resposta


def test_modo_invalido_explica_as_opcoes():
    assert "Companheiro e Coach" in nova_solis().trocar_modo("chefe")
