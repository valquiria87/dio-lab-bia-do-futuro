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

---

## Checklist de Desenvolvimento — Base de Conhecimento SoLis

A base de conhecimento da SoLis é maior que os dados de uma pessoa. Este checklist é o mapa do produto inteiro, com o estado real de cada item nesta entrega: marcado é o que já existe no repositório, desmarcado é próximo passo — sem fingir prontidão.

### 1. Conhecimento financeiro

- [x] Criar documento de educação financeira. → `docs/conhecimento-financeiro.md`
- [x] Documentar conceitos de receitas, despesas e orçamento.
- [x] Incluir conteúdos sobre dívidas, juros e crédito.
- [x] Incluir planejamento financeiro e metas.
- [x] Utilizar fontes oficiais brasileiras. → fontes nomeadas no documento, com URL; valores só entram com data de consulta.

### 2. Conhecimento comportamental

- [x] Criar documento sobre acessibilidade cognitiva. → `docs/conhecimento-comportamental.md`
- [x] Pesquisar funções executivas e memória de trabalho.
- [x] Documentar dificuldades de iniciação e conclusão de tarefas.
- [x] Incluir estratégias para redução de impulsividade.
- [x] Desenvolver orientações de comunicação acolhedora e sem julgamentos.
- [x] Considerar diferentes perfis neurodivergentes.

### 3. Dados individuais dos usuários

- [x] Criar base de dados com usuários fictícios. → Marina, em `data/perfil_pessoa.json`
- [x] Estruturar cadastro de receitas e despesas. → `data/transacoes.csv`
- [x] Estruturar compromissos e vencimentos. → `vencimentos_fixos` no perfil
- [x] Criar cadastro de metas financeiras. → `metas` no perfil, com valor guardado
- [x] Armazenar preferências de comunicação. → modo preferido, gargalos e preferências no perfil
- [ ] Implementar proteção e isolamento dos dados pessoais. → próximo passo: cada pessoa só acessa a própria base; neste protótipo os dados são fictícios e locais.

### 4. Catálogo de produtos financeiros

- [ ] Cadastrar contas bancárias e digitais.
- [ ] Cadastrar cartões de crédito.
- [ ] Cadastrar empréstimos.
- [ ] Cadastrar financiamentos.
- [ ] Cadastrar investimentos.
- [ ] Cadastrar seguros.
- [ ] Cadastrar previdência privada.
- [ ] Registrar taxas, tarifas, custos e requisitos.
- [ ] Registrar benefícios, riscos e limitações.
- [ ] Identificar instituições responsáveis.

> Estrutura definida, catálogo ainda não populado: nenhum produto entra sem fonte oficial, URL e data de consulta. Inventar taxa para "completar a tabela" é exatamente a alucinação que a SoLis existe para evitar.

### 5. Fontes oficiais

- [x] Integrar informações do Banco Central. → fonte nomeada e referenciada; integração automática é próximo passo.
- [x] Integrar informações da CVM. → idem.
- [x] Integrar informações da SUSEP. → idem.
- [x] Integrar informações da B3. → idem.
- [x] Integrar informações do Tesouro Direto. → idem.
- [ ] Cadastrar fontes oficiais das instituições financeiras.
- [x] Registrar URLs, datas de consulta e referências. → regra adotada: todo dado externo carrega URL e data.

### 6. Atualização dos produtos

- [ ] Criar rotina de atualização periódica.
- [ ] Implementar consulta às fontes oficiais sob demanda.
- [ ] Registrar histórico de alterações.
- [ ] Identificar produtos descontinuados.
- [ ] Identificar informações vencidas ou desatualizadas.
- [ ] Implementar estados de confiabilidade dos dados.

> Desenho: cada item do catálogo carrega data de consulta e estado de confiabilidade (atual, vencendo, vencido). Dado vencido não é citado como fato — a SoLis diz que precisa conferir.

### 7. Segurança e prevenção de alucinações

- [ ] Implementar recuperação de informações por RAG. → próximo passo; neste protótipo o contexto é montado direto dos arquivos.
- [x] Exigir fontes verificáveis para informações sobre produtos.
- [x] Diferenciar fatos, cálculos, estimativas e sugestões.
- [x] Impedir respostas baseadas em informações inexistentes. → regra dura do system prompt, etapa 3.
- [x] Implementar confirmação de dados ambíguos. → a SoLis confirma antes de registrar quando o valor ou a descrição são ambíguos.
- [ ] Garantir isolamento dos dados dos usuários.
- [ ] Implementar controle de acesso e proteção de informações.

### 8. Testes e validação

- [ ] Criar perguntas de teste financeiro.
- [ ] Testar respostas com informações incompletas.
- [ ] Testar identificação de dados desatualizados.
- [ ] Testar comparação de produtos.
- [ ] Testar cálculos financeiros.
- [ ] Testar comportamento diante de informações desconhecidas.
- [ ] Documentar resultados e corrigir falhas.

> Estes itens são a etapa 5 do desafio (avaliação e métricas) e serão executados sobre o protótipo da etapa 4, com resultados reais registrados.

### Resultado esperado

Uma base de conhecimento confiável, organizada, atualizável e segura, capaz de fornecer informações financeiras e comportamentais à agente SoLis, permitindo respostas personalizadas, fundamentadas e sem informações inventadas.
