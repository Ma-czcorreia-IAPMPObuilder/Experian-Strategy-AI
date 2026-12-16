# Documento de Produto — Experian Strategy AI (PME)

## Resumo executivo
Copiloto financeiro para pequenas e médias empresas, com foco em recebíveis vencidos, priorização de cobrança e preservação do relacionamento com o cliente. O agente X transforma dados sintéticos e regras explicáveis em visão de criticidade, régua sugerida e rascunhos de comunicação para revisão humana.

## Dor, persona e oportunidade
**Persona primária:** proprietário, controller ou analista financeiro de PME que acumula atividades de faturamento, cobrança e gestão de caixa.

**Dor:** a carteira é acompanhada de modo fragmentado; a priorização tende a ser manual, o canal nem sempre reflete o perfil de contato e o custo de cobrança pode superar o valor incremental esperado.

**Job to be done:** “Quando tenho títulos vencidos, quero saber quem tratar primeiro, qual canal respeita o consentimento e qual sequência tem melhor custo-benefício, sem prejudicar a relação comercial.”

## Tamanho e impacto (hipótese a validar)
Hipótese bottom-up: 100 mil PMEs elegíveis, 20% com uso recorrente e 30 minutos poupados por empresa por semana. Isso equivale a 20 mil empresas × 0,5 hora × 52 semanas = **520 mil horas/ano de capacidade potencial**. Trata-se de sizing ilustrativo, não TAM validado nem resultado observado. Validar base elegível, frequência, baseline de horas e valor-hora em pesquisa/piloto.

## Alternativas atuais
Planilhas e ERP; régua fixa sem contexto; BPO de cobrança; operação manual por telefone/e-mail; dashboards sem recomendação acionável. O diferencial proposto é combinar explicabilidade, simulação de custo de canal, orientação consultiva e decisão humana em um fluxo único.

## Solução e hipótese
O X prioriza recebíveis; o endpoint determinístico calcula criticidade; associa perfil e score/rating sintéticos; considera canais elegíveis e custos unitários ilustrativos; sugere cadência e prepara mensagem consultiva.

**Hipótese:** uma recomendação contextual com régua econômica, respeito ao consentimento e revisão humana reduz o tempo de preparação e o custo por contato efetivo, sem elevar reclamações, opt-out ou contatos indevidos.

## Métricas
**North Star:** planos de cobrança revisados por humano e cujo resultado foi conciliado.

Indicadores: ativação; tempo até primeira estratégia; taxa de edição/rejeição; custo por estratégia e contato efetivo; promessa de pagamento; recuperação conciliada; reclamações/opt-out; ações externas sem aprovação (guardrail = zero).

## Escopo
**MVP:** dados sintéticos; painel de recebíveis; score/rating/perfil simulados; indicação de canal (sem dados reais de contato); régua; custo estimado; rascunho; aprovação/rejeição; explicação e logs técnicos.

**Fora de escopo:** consultas privadas Serasa Experian; score oficial; concessão de crédito; negativação; envio real; pagamentos; integração CRM/ERP; alteração cadastral. Esses pontos exigem contratos, base legal, autenticação, qualidade de dados e governança específicos.

## Critérios de sucesso do piloto
Tempo de preparação reduzido versus baseline; ganho de cobertura da régua; custo por contato efetivo reduzido; qualidade da recomendação (aceitação/edição/rejeição); taxa de regularização conciliada; reclamações e opt-out sem piora. Medir por grupo de controle e cortes de análise definidos no desenho analítico.

## Evolução do produto — saúde financeira, crédito e risco
A jornada conecta fluxo de caixa, recebíveis e estrutura de dívida. O painel apresenta cobertura de caixa de curto prazo, atraso relativo, concentração por cliente e cenários de recebimentos/saídas. O simulador compara custos nominais fictícios e oferece trilha educativa para organizar evidências após negativa.
A área de Riscos explica sinais por cliente (dias em atraso, exposição e concentração), mitigação e consequências operacionais possíveis. O índice é heurística demonstrativa, não score de bureau, PD, perda esperada ou decisão automatizada.

## Tela Inicial — cockpit de decisão da PME
A Tela Inicial é a porta de entrada e consolida os sinais da jornada: caixa e cobertura de obrigações, principais exposições por cliente, risco operacional prioritário, cuidados de crédito/endividamento, ações e recomendações pendentes, status das integrações e governança. Cada painel combina indicador, contexto, orientação e CTA para aprofundamento na página lateral. O usuário pode ocultar/reexibir painéis e reorganizar a ordem de leitura. A preferência é local ao navegador; os indicadores são derivados dos mesmos dados sintéticos das páginas de domínio.


## Atualização — relatórios e qualidade da base
A visão de produto se completa com Relatórios consolidados para leitura de caixa, recebíveis, exposição e planos, e com Configurações para importar uma base de clientes demonstrativa sem duplicidade. O piloto deve validar se a consolidação reduz tempo de análise e se as regras de identidade refletem o cadastro do ERP real. A importação desta branch é local; não é fonte de dados empresarial.


## Dataset e cenários demonstrativos (versão 24 PMEs)
A fonte de demonstração foi ampliada para 24 PMEs sintéticas e está versionada em data/demo_portfolio.json. Cada registro tem ID estável, setor, porte, persona, região, contexto, comportamento de pagamento, score/rating fictícios, perfil, fatores operacionais, permissões de canal e um recebível. A amostra cobre distribuição, varejo, materiais, serviços, atacado, tecnologia, saúde, energia solar, alimentação, automotivo, educação, agronegócio, moda, logística, indústria, pet, construção, gráfica, comércio eletrônico e transporte.

A amostra reconcilia 18 títulos vencidos (R$ 291.900), seis a vencer (R$ 60.500) e carteira total de R$ 352.400. Dois registros sinalizam contestação explícita. A PME agregada de referência tem premissas separadas de caixa inicial (R$ 82.000), obrigações de curto prazo (R$ 98.000) e saídas operacionais (R$ 145.000 em 30 dias). Esses valores não são dados observados.

## Diferenciação e benchmark
O benchmark de dezembro de 2026, em docs/benchmark/BENCHMARK_MERCADO_PME_2026-12.md, mapeia bureaus, ERPs e plataformas de cobrança. O agente do Serasa Recupera anunciado em 03/12/2026 torna a recomendação de cobrança por IA uma capacidade já anunciada no mercado. A hipótese de posicionamento do X passa a ser uma camada transversal que conecta contexto operacional, caixa, recebíveis, contestação, risco e planos supervisionados. Essa hipótese precisa de discovery/piloto; não é afirmação de superioridade competitiva.
