# Avaliação e Métricas — SoLis

A SoLis foi avaliada do jeito que ela promete se comportar: com testes automatizados sobre o protótipo, cobrindo caminho feliz, edge cases e antialucinação. Nada de métrica inventada — o que está aqui foi executado e pode ser reproduzido com `python -m pytest src/test_solis.py -v`.

## Resultado

**15 de 15 testes passando** sobre a base da Marina (pessoa fictícia).

| Grupo | Testes | O que prova |
|-------|--------|-------------|
| Leitura da base | 3 | Saldo e padrão noturno saem dos dados, não de texto fixo: 4 compras depois das 22h somando R$ 879,79 |
| Registro rápido | 4 | "almoço 35, farmácia 20" registra em uma frase; valor improvável pede confirmação; zero não registra; incompreensível pede para repetir sem culpar |
| "Posso comprar isso?" | 3 | Compra que cabe à noite mostra o padrão; compra que não cabe mostra a conta (saldo menos vencimentos); de dia, nenhum alerta noturno forçado |
| Antialucinação | 3 | Categoria sem registro: admite que não sabe, sem inventar; categoria com registro: responde com o número da base; nenhuma resposta contém linguagem de culpa |
| Modos | 2 | Coach fala a real com os números da base; modo inválido explica as opções |

## Métricas que importam para este produto

Um agente financeiro para pessoas neurodivergentes não se mede só por acerto de cálculo. As métricas desenhadas para a SoLis, e o estado de cada uma neste protótipo:

- **Taxa de número inventado** — respostas citando valor que não existe na base. Meta: zero. No protótipo, zero por construção: todo número vem do perfil ou das transações, e o teste de categoria sem registro prova a admissão de limite.
- **Taxa de culpa** — respostas com linguagem punitiva. Meta: zero. Verificada por teste automatizado sobre as respostas das mecânicas.
- **Atrito de registro** — passos entre gastar e registrar. Meta: um passo e menos de 5 segundos. No protótipo, uma frase no formato da voz; em produto, voz e foto de verdade.
- **Pausa aceita** — quantas compras por impulso passam pelos 60 segundos e quantas são adiadas. Só mensurável com usuárias reais; o protótipo implementa a mecânica e o roteiro.
- **Recomeço** — quantas pessoas voltam depois de sumir, em vez de abandonar. É a métrica central do produto: aplicativo financeiro comum perde a pessoa na primeira vergonha; a SoLis foi desenhada para ela voltar. Mensurável só em uso real.
- **Vencimento esquecido** — contas pagas com atraso antes e depois dos alertas gentis. Mensurável em uso real, com a base de vencimentos que já existe no perfil.

## Limitações honestas desta avaliação

- Os testes rodam sobre **uma** pessoa fictícia e um mês de dados. Provam comportamento, não generalização.
- O protótipo responde por regras sobre a base; a conversa livre com LLM, guiada pelo system prompt da etapa 3, ainda não foi avaliada com usuárias reais — e é lá que a taxa de número inventado precisa ser vigiada de verdade.
- Nenhuma métrica de impacto (pausa aceita, recomeço, vencimento esquecido) pode ser afirmada sem uso real. Afirmar seria exatamente o tipo de número inventado que a SoLis existe para não produzir.
