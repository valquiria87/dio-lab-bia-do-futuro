"""
SoLis — agente financeira para pessoas neurodivergentes (protótipo).

Lê a base de conhecimento (perfil + transações de uma pessoa fictícia) e
responde com as mecânicas desenhadas na documentação:
registro rápido, botão de pausa, "posso comprar isso?", alerta de padrão
e recomeço sem culpa. Nenhum número é inventado: tudo sai da base.
"""

import csv
import json
import re
from datetime import date
from pathlib import Path

BASE = Path(__file__).parent.parent / "data"


def reais(valor: float) -> str:
    """Formata número como moeda brasileira: 1847.5 -> 'R$ 1.847,50'."""
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


class SoLis:
    def __init__(self, pasta_dados: Path = BASE):
        self.perfil = json.loads((pasta_dados / "perfil_pessoa.json").read_text(encoding="utf-8"))
        with open(pasta_dados / "transacoes.csv", encoding="utf-8") as arquivo:
            self.transacoes = list(csv.DictReader(arquivo))
        self.modo = self.perfil.get("modo_preferido", "companheiro")

    # ---------- leitura da base ----------
    def saldo(self) -> float:
        return float(self.perfil["saldo_atual"])

    def vencimentos_restantes(self, hoje: date) -> list[dict]:
        """Vencimentos fixos do mês que ainda não chegaram."""
        return [v for v in self.perfil["vencimentos_fixos"] if v["dia"] > hoje.day]

    def compras_noturnas(self) -> tuple[int, float]:
        """Padrão de impulso: compras online depois das 22h."""
        noturnas = [
            t for t in self.transacoes
            if t["categoria"] == "compras" and t["hora"] >= "22:00"
        ]
        return len(noturnas), sum(float(t["valor"]) for t in noturnas)

    def gasto_por_categoria(self, categoria: str) -> float | None:
        """Soma de uma categoria no registro; None se não houver registro."""
        itens = [t for t in self.transacoes if t["categoria"] == categoria]
        if not itens:
            return None
        return sum(float(t["valor"]) for t in itens)

    # ---------- mecânicas ----------
    def registrar(self, texto: str) -> str:
        """Registro rápido no formato da voz: 'almoço 35, farmácia 20'."""
        partes = [p.strip() for p in texto.split(",") if p.strip()]
        registrados = []
        for parte in partes:
            achado = re.match(r"(.+?)\s+(\d+(?:[.,]\d{1,2})?)$", parte)
            if not achado:
                return (f"Não consegui entender '{parte}'. "
                        "Fala de novo no formato 'almoço 35'?")
            descricao, valor = achado.group(1), float(achado.group(2).replace(",", "."))
            if valor <= 0:
                return "Valor zero ou negativo eu não registro. Qual foi o valor certo?"
            if valor >= 1000:
                return (f"{descricao} de {reais(valor)}? Se for um valor menor, "
                        "me confirma antes de eu registrar.")
            registrados.append(f"{descricao} {reais(valor)}")
        return "Registrado: " + " e ".join(registrados) + ". Pronto, pode guardar o celular."

    def posso_comprar(self, valor: float, hoje: date, hora: int) -> str:
        """Responde 'posso comprar isso?' com o contexto real da base."""
        saldo = self.saldo()
        restantes = self.vencimentos_restantes(hoje)
        total_restante = sum(v["valor"] for v in restantes)
        livre = saldo - total_restante
        qtd_noturnas, soma_noturnas = self.compras_noturnas()

        linhas = [
            f"Vamos olhar juntas, pelos seus registros: seu saldo é {reais(saldo)}.",
        ]
        if restantes:
            nomes = ", ".join(v["descricao"].lower() for v in restantes)
            linhas.append(
                f"Ainda faltam vencimentos de {reais(total_restante)} este mês ({nomes}), "
                f"então o que está livre de verdade é {reais(livre)}."
            )
        if valor > livre:
            linhas.append(
                f"Essa compra de {reais(valor)} não cabe agora sem deixar conta descoberta. "
                "Quer que eu te mostre quando ela cabe?"
            )
            return " ".join(linhas)
        linhas.append(f"A compra de {reais(valor)} cabe sem apertar os vencimentos.")
        if hora >= 22 and qtd_noturnas:
            linhas.append(
                f"Só um contexto: suas últimas {qtd_noturnas} compras online foram depois "
                f"das 22h, somando {reais(soma_noturnas)}, e agora já passou das 22h. "
                "Quer decidir amanhã de manhã, ou prefere comprar agora sabendo disso?"
            )
        linhas.append("A decisão é sua.")
        return " ".join(linhas)

    def pausa(self, valor: float, hoje: date) -> str:
        """Botão de pausa: 60 segundos guiados antes da compra por impulso."""
        meta = self.perfil["metas"][0]
        falta_meta = meta["valor_necessario"] - meta["valor_guardado"]
        return (
            "Vamos respirar 60 segundos juntas? Me conta: o que você está sentindo agora — "
            "cansaço, tédio, vontade de recompensa? Enquanto isso, olha o contexto, pelos "
            f"seus registros: essa compra é {reais(valor)}, seu saldo é {reais(self.saldo())} "
            f"e faltam {reais(falta_meta)} para a sua meta de {meta['meta'].lower()}. "
            "Dá para esperar até amanhã e decidir com a cabeça fria? Se decidir comprar, "
            "eu registro sem comentário nenhum."
        )

    def alerta_padrao(self) -> str:
        qtd, soma = self.compras_noturnas()
        if not qtd:
            return "Nos seus registros não aparece padrão de compra noturna. Segue assim."
        return (
            f"Suas últimas {qtd} compras online foram depois das 22h, somando {reais(soma)}. "
            "Quer que eu te avise quando passar das 22h e você abrir uma loja?"
        )

    def recomeço(self) -> str:
        return ("Você voltou, é isso que importa. Sem problema nenhum ter sumido — "
                "a gente continua de onde parou. Quer registrar só o de hoje?")

    def quanto_gastei(self, categoria: str) -> str:
        total = self.gasto_por_categoria(categoria)
        if total is None:
            return (f"Nos seus registros não tem nenhum gasto de {categoria}, então eu não "
                    "sei te dizer esse valor sem inventar. Se você me falar os valores, "
                    "eu registro agora e passo a acompanhar.")
        return f"Pelos seus registros de dezembro, você gastou {reais(total)} com {categoria}."

    def trocar_modo(self, modo: str) -> str:
        if modo not in ("companheiro", "coach"):
            return "Os modos são Companheiro e Coach. Qual você quer?"
        self.modo = modo
        if modo == "coach":
            qtd, soma = self.compras_noturnas()
            meta = self.perfil["metas"][0]
            return (
                f"Modo Coach, então. A real, pelos seus registros: você guardou "
                f"{reais(meta['valor_guardado'])} de {reais(meta['valor_necessario'])} da "
                f"reserva, e dezembro teve {reais(soma)} em {qtd} compras online depois das "
                "22h. O que você vai fazer diferente em janeiro: pausa ativada à noite ou "
                "limite de compra online? Escolhe um, a gente acompanha."
            )
        return "Modo Companheiro ativado. Sem cobrança, um passo por vez."


def demonstracao() -> None:
    solis = SoLis()
    hoje = date(2026, 12, 29)
    print("SoLis — protótipo sobre a base da Marina (pessoa fictícia)\n")
    print("1) Registro rápido por voz")
    print("   Marina: almoço 35, farmácia 20")
    print(f"   SoLis: {solis.registrar('almoço 35, farmácia 20')}\n")
    print("2) Posso comprar isso? (23h12)")
    print("   Marina: posso comprar esse tênis de 320 reais?")
    print(f"   SoLis: {solis.posso_comprar(320.0, hoje, hora=23)}\n")
    print("3) Botão de pausa")
    print(f"   SoLis: {solis.pausa(320.0, hoje)}\n")
    print("4) Alerta de padrão")
    print(f"   SoLis: {solis.alerta_padrao()}\n")
    print("5) Recomeço sem culpa")
    print("   Marina: sumi por três semanas, nem registrei nada...")
    print(f"   SoLis: {solis.recomeço()}\n")
    print("6) Número que não está na base")
    print("   Marina: quanto eu gastei com transporte esse mês?")
    print(f"   SoLis: {solis.quanto_gastei('transporte')}\n")
    print("7) Modo Coach")
    print(f"   SoLis: {solis.trocar_modo('coach')}")


if __name__ == "__main__":
    demonstracao()
