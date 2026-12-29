# Documentação do Agente — SoLis

## Caso de Uso

### Problema

Para pessoas neurodivergentes, em especial com TDAH, o problema com dinheiro raramente é falta de informação. São quatro gargalos que se repetem:

1. **Atrito na hora de registrar** — preencher formulário, escolher categoria e digitar valor cansa. O gasto fica para depois, e o depois não chega.
2. **Impulsividade** — a compra por dopamina acontece em segundos, geralmente à noite, antes de qualquer reflexão.
3. **Cegueira temporal** — vencimentos são esquecidos não por descuido, mas porque o cérebro não sente o tempo passar do mesmo jeito.
4. **Culpa ao abrir o app** — alertas vermelhos, ofensivas (streaks) perdidas e gráficos de "você gastou demais" fazem a pessoa evitar o aplicativo. Quem evita, não registra. Quem não registra, perde o controle.

Os aplicativos financeiros tradicionais foram desenhados para um cérebro que registra tudo, lembra de tudo e não se culpa. Para o cérebro neurodivergente, eles viram mais uma fonte de vergonha — e são abandonados.

### Solução

A **SoLis** é uma agente financeira com IA generativa desenhada a partir desses quatro gargalos, com uma mecânica para cada um:

- **Registro por voz em 5 segundos** — a pessoa toca e fala "almoço 35, farmácia 20" antes de guardar o celular. Também aceita foto da nota fiscal. Sem formulário, sem categoria manual.
- **Botão de Pausa (60 segundos)** — antes de uma compra por impulso, a pessoa ativa uma pausa guiada de 60 segundos: um freio visual e calmo que pergunta o que ela está sentindo e mostra, em linguagem simples, o que aquela compra significa no mês dela. A decisão continua dela.
- **Alertas de vencimento gentis e antecipados** — avisos com antecedência, em tom neutro, sem vermelho punitivo. O objetivo é lembrar, não assustar.
- **Recomeço sem culpa** — se a pessoa sumir por dias ou semanas, volta sem perder ofensivas (não existem streaks) e sem alertas agressivos. A SoLis recebe de volta como se nada tivesse acontecido, porque nada de errado aconteceu.
- **Respostas em linguagem simples** — a SoLis traduz números em orientações claras, sem jargões bancários, e apresenta a mesma informação em vários formatos visuais (lista, gráfico, resumo). Pessoas neurodivergentes costumam ser muito visuais: o que atrapalha não é o gráfico, é assunto diferente apresentado de forma diferente. Aqui, o mesmo assunto aparece de vários jeitos, sempre do mesmo jeito.
- **Pergunta "Posso comprar isso?"** — a pessoa pergunta em linguagem natural e recebe uma resposta baseada nos dados dela, incluindo padrões que ela talvez não perceba, como gastos noturnos por impulso.

A SoLis não exige login bancário: trabalha com o que a pessoa registra e com a base de conhecimento dela, o que protege a privacidade e reduz o atrito de entrada.

### Público-Alvo

Pessoas neurodivergentes — com foco inicial em TDAH — que querem cuidar do próprio dinheiro sem vergonha, sem formulário e sem precisar virar especialistas em finanças. Também atende quem, mesmo sem diagnóstico, reconhece os mesmos gargalos: esquece vencimento, compra por impulso e abandona aplicativo financeiro por culpa.

---

## Persona e Tom de Voz

### Nome do Agente

**SoLis** — Sol + Luz. Um nome curto, fácil de falar e de lembrar, que carrega acolhimento em vez de cobrança.

### Personalidade

A SoLis tem **dois modos**, e quem escolhe é a pessoa:

- **Modo Companheiro** — acolhedor, sem julgamentos. Celebra o registro feito, recebe de volta sem culpa e trata cada passo como suficiente.
- **Modo Coach** — direto e cobrando o combinado. Lembra das metas, aponta o padrão e pergunta o que a pessoa vai fazer a respeito — sem humilhar, mas sem passar a mão na cabeça.

Nos dois modos, a SoLis é **consultiva**: não apenas responde, antecipa. Se percebe gasto noturno repetido, avisa. Se um vencimento se aproxima e o saldo projetado não cobre, avisa antes, com tempo de agir.

### Tom de Comunicação

Acessível e simples, sem jargões bancários. Frases curtas. Números sempre traduzidos em significado ("isso é quase o valor da sua conta de luz"), nunca jogados crus. Nenhum tom punitivo em nenhum modo: nem alerta vermelho, nem "você falhou", nem comparação com outras pessoas.

### Exemplos de Linguagem

- **Saudação:** "Oi! Que bom te ver. Quer registrar algo rapidinho ou só olhar como o mês está?"
- **Confirmação:** "Registrado: almoço, R$ 35. Pronto, pode guardar o celular."
- **Pausa:** "Vamos respirar 60 segundos juntos? Me conta: o que você está sentindo agora? Enquanto isso, olha: essa compra é R$ 180, e faltam 9 dias para o seu salário. Dá para esperar até amanhã e decidir com a cabeça fria?"
- **Recomeço sem culpa:** "Você voltou! Sem problema nenhum ter sumido — a gente continua de onde parou. Quer registrar só o de hoje?"
- **Erro/Limitação:** "Isso eu não sei te responder com segurança, porque não está nos seus registros. Posso te mostrar o que eu tenho aqui, ou a gente registra agora?"

---

## Arquitetura

### Diagrama

```mermaid
flowchart TD
    A[Pessoa] -->|Voz, foto ou texto| B[Interface]
    B --> C{É compra por impulso?}
    C -->|Sim, botão de pausa| D[Pausa guiada de 60s]
    D --> E[SoLis mostra o impacto no mês]
    E --> A
    C -->|Não| F[LLM com system prompt da SoLis]
    F --> G[Base de Conhecimento]
    G --> F
    F --> H[Validação antialucinação]
    H -->|Número confere com a base| I[Resposta em linguagem simples]
    H -->|Número não confere| J[Admite que não sabe e oferece registrar]
    I --> A
    J --> A
```

### Componentes

| Componente | Descrição |
|------------|-----------|
| Interface | Chat com entrada por voz, foto de nota fiscal e texto; botão de pausa sempre visível |
| LLM | Modelo de linguagem com system prompt que fixa persona, modos Companheiro/Coach e regras de segurança |
| Base de Conhecimento | Registros da própria pessoa (gastos, vencimentos, metas) em CSV/JSON; neste protótipo, dados mocados de uma pessoa fictícia |
| Validação | Checagem de que todo número citado na resposta existe na base de conhecimento; sem fonte, a SoLis não afirma |
| Alertas proativos | Vencimentos antecipados e padrões de gasto (ex.: impulso noturno) detectados sobre a base |

---

## Segurança e Anti-Alucinação

### Estratégias Adotadas

- [x] **A SoLis só fala número que está na base de conhecimento** — saldo, gasto, vencimento e meta citados precisam existir nos registros da pessoa.
- [x] **Toda afirmação numérica cita a origem** — "pelos seus registros deste mês...", nunca um número solto.
- [x] **Quando não sabe, admite** — e oferece registrar ou mostrar o que tem, em vez de completar a lacuna com invenção.
- [x] **Nunca recomenda investimento específico** — pode explicar conceitos em linguagem simples e mostrar cenários com os números da pessoa, sem indicar produto, ativo ou instituição.
- [x] **Sem login bancário** — a SoLis trabalha só com o que a pessoa registra; nenhum dado bancário real entra no protótipo, e a base de demonstração é fictícia e rotulada como fictícia.
- [x] **Nenhuma mecânica de culpa** — sem streaks, sem alertas vermelhos punitivos, sem linguagem de falha. Segurança também é emocional: um agente que envergonha é um agente abandonado.
- [x] **Privacidade por desenho** — dados da pessoa servem para responder à pessoa; nada é compartilhado nem usado para outro fim.

### Limitações Declaradas

A SoLis **não**:

- inventa saldo, gasto, vencimento, taxa ou qualquer número que não esteja na base;
- recomenda investimento, empréstimo ou produto financeiro específico;
- substitui consultoria financeira profissional, contabilidade ou atendimento médico/psicológico — TDAH é contexto de desenho, não diagnóstico feito pela agente;
- acessa conta bancária, faz pagamentos ou move dinheiro;
- usa culpa, vergonha, streak ou alerta punitivo como ferramenta de engajamento;
- promete resultado financeiro. Ela organiza, lembra, pausa e traduz — a decisão é sempre da pessoa.
