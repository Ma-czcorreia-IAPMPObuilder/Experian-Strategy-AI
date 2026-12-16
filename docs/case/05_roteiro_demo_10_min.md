# Roteiro de Demonstração — 10 minutos

**Objetivo da demo:** provar a jornada da carteira à decisão aprovada, mostrando como X ajuda sem executar ações externas.

## 0:00–1:00 | Enquadramento
Abrir Tela Inicial. Explicar a dor: a PME tem recebíveis, compromissos e sinais de risco dispersos e precisa saber o que fazer primeiro. Dizer claramente que a base é sintética.

## 1:00–2:30 | Cockpit e leitura financeira
Percorrer os oito widgets da Tela Inicial. Abrir Financeiro, explicar cobertura de caixa, concentração e cenários de 30 dias. Separar números da demonstração de resultados reais.

## 2:30–4:00 | Cobrança e agente X
Abrir Cobrança e Recebíveis, selecionar um recebível, gerar a estratégia e explicar criticidade, canal elegível, régua e custo ilustrativo. Em Converse com X, pedir priorização da carteira e criação de um plano de follow-up.

## 4:00–5:00 | Plano e HITL
Abrir Planos de Ações. Editar uma ação, mostrar o histórico e explicar aprovar/rejeitar/contraproposta. Reforçar: o estado é local e demonstrativo; nenhum contato ou pagamento é executado.

## 5:00–6:30 | Relatórios consolidados
Abrir Relatórios. Mostrar KPIs alinhados ao Financeiro, aging da carteira, exposição por cliente, cenários, status de planos e qualidade das integrações. Exportar CSV ou usar Imprimir / Salvar como PDF.

## 6:30–8:30 | Configurações e deduplicação
Abrir Configurações. Baixar o modelo CSV (ou usar um arquivo sintético previamente preparado), selecionar e mostrar a prévia sem gravar. Confirmar a importação. Em seguida, executar ERP PME Demo duas vezes: a segunda execução deve mesclar/detectar os mesmos IDs externos sem elevar a contagem de novos clientes. Mostrar conflitos encaminhados para revisão e a opção de exportar/limpar a base.

## 8:30–9:30 | Integrações e limites
Abrir Integrações. Mostrar status real consultado, fallback do BCB se indisponível e modo determinístico quando a chamada ao modelo não está configurada. Não alegar integração real com ERP nem chamadas remotas que não tenham sido verificadas.

## 9:30–10:00 | Fechamento
Resumo: X interpreta e organiza; ferramentas determinísticas calculam; pessoa responsável decide. Próximo gate: Preview validado, E2E, integração autorizada e piloto com baseline. Produção só após aprovação explícita do Product Owner.

### Plano de contingência
- Se a OpenAI não estiver configurada: usar o botão de demonstração local e declarar deterministic-demo.
- Se BCB/SGS estiver indisponível: mostrar o aviso e abrir Integrações.
- Se não houver arquivo CSV: baixar o modelo, ou executar ERP PME Demo.
- Se o navegador bloquear download/impressão: seguir mostrando a prévia na tela.
