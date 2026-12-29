# Base de Conhecimento — SoLis

## Dados Utilizados

A SoLis trabalha com a base de uma pessoa fictícia, a Marina, designer freelancer de 29 anos com TDAH. Todos os dados são **mocados e rotulados como fictícios** — nenhum dado real de nenhuma pessoa entra neste projeto. A base foi desenhada para mostrar os padrões que a agente precisa enxergar: compras por impulso à noite, vencimentos fixos ao longo do mês e registros feitos por voz e foto, do jeito que a pessoa realmente registra.

| Arquivo | Formato | Utilização na Agente |
|---------|---------|---------------------|
| `perfil_pessoa.json` | JSON | Quem é a pessoa: renda, saldo, metas, vencimentos fixos, gargalos cognitivos e preferências de comunicação. Personaliza tom, alertas e respostas. |
| `transacoes.csv` | CSV | Histórico de gastos e receitas de dezembro de 2026, com hora e origem do registro (voz, foto, manual, automático). É daqui que a SoLis detecta padrão de impulso noturno e responde "posso comprar isso?". |
| `historico_atendimento.csv` | CSV | Interações anteriores com a agente, para manter continuidade sem a pessoa precisar repetir contexto. |
| `produtos_financeiros.json` | JSON | Conceitos e produtos explicados em linguagem simples. A SoLis usa para **explicar**, nunca para recomendar produto específico. |

## Adaptações nos Dados

Os dados originais do lab (perfil de investidor genérico e transações sem hora) foram adaptados ao caso de uso:

- **`perfil_investidor.json` → `perfil_pessoa.json`** — o centro deixa de ser "perfil de investidor" e passa a ser a pessoa: contexto cognitivo, gargalos, preferências de comunicação, modo preferido (Companheiro ou Coach), metas com valor já guardado e vencimentos fixos com dia do mês.
- **`transacoes.csv` ganhou duas colunas** — `hora`, porque o padrão de impulso da Marina acontece depois das 22h e sem hora ele é invisível; e `origem_registro` (voz, foto_nota, manual, automatico), porque a SoLis precisa saber como a pessoa registra para reforçar o caminho de menor atrito.
- **Os padrões foram plantados de propósito e são verificáveis**: 4 compras online entre 22h37 e 23h52 somando R$ 879,79; delivery noturno em 2 noites; nenhum registro manual de gasto pequeno durante o dia — os pequenos entram por voz. A SoLis não "descobre" esses padrões por mágica: eles estão nos dados, e a etapa de métricas confere se ela os lê corretamente.

## Estratégia de Integração

### Como os dados são carregados?

Os arquivos CSV/JSON são carregados no início da sessão e resumidos num contexto estruturado: perfil, saldo, metas, vencimentos próximos e transações do mês. No protótipo, a leitura é feita com Pandas e json, sem banco de dados e sem login bancário — coerente com o desenho da SoLis, que só trabalha com o que a pessoa registra.

### Como os dados são usados no prompt?

O contexto montado entra junto ao system prompt, com uma regra dura: **todo número citado na resposta precisa existir nesse contexto**. Se a pessoa pergunta algo que não está na base — um gasto não registrado, uma taxa, um saldo de outra conta — a SoLis admite que não sabe e oferece registrar. A base é a única fonte de verdade numérica da agente; o modelo de linguagem traduz e acolhe, mas não inventa número.

## Exemplo de Contexto Montado

```
Dados da pessoa (fictícia):
- Nome: Marina, 29 anos, designer freelancer
- Renda mensal média: R$ 4.200,00 (recebe dia 5)
- Saldo atual: R$ 1.847,50
- Modo preferido: Companheiro
- Gargalos: atrito para registrar, impulso à noite, esquecer vencimentos, culpa

Metas:
- Reserva de emergência: R$ 1.350,00 de R$ 9.000,00
- Notebook novo: R$ 600,00 de R$ 4.500,00

Vencimentos fixos do mês:
- Dia 10: Aluguel R$ 1.100,00 (pago)
- Dia 15: Internet R$ 119,90 (pago)
- Dia 18: Conta de luz ~R$ 165,00 (pago R$ 172,40)
- Dia 20: Plano de saúde R$ 289,00 (pago)
- Dia 22: Streaming de música R$ 21,90 (pago)
- Dia 25: Streaming de vídeo R$ 39,90 (pago)

Padrão detectado nas transações de dezembro:
- 4 compras online depois das 22h, somando R$ 879,79
- Gastos pequenos entram por voz; mercado entra por foto da nota
```
