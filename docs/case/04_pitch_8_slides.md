# Pitch executivo — Experian Strategy AI (8 slides)

**Tese:** X transforma dados financeiros e de recebíveis de uma PME em uma sequência explicável de prioridades e planos revisáveis. Não substitui ERP, bureau ou motor de cobrança; conecta a leitura operacional e mantém HITL.

## 1. Capa — da carteira à decisão
**Experian Strategy AI**  
Copiloto financeiro e de cobrança para PMEs.  
X conecta caixa, recebíveis, contextos de clientes, risco operacional e planos de ação em uma jornada única.  
Status: versão demonstrativa com 24 PMEs sintéticas; Preview em revisão; sem ações externas.

## 2. A dor — o atraso não tem uma única causa
Uma PME precisa distinguir atraso recorrente, ciclo de repasse, glosa, contestação comercial, aceite de entrega, sazonalidade e vencimento futuro. Uma régua uniforme pode pressionar o cliente errado e não resolver o problema que impede o recebimento.  
O desafio do produto não é só localizar quem deve: é entender o contexto do título, o impacto no caixa e a próxima ação responsável.  
A hipótese de valor exige entrevistas e piloto; os 24 perfis desta versão são fictícios, não entrevistas nem clientes reais.

## 3. A amostra — um portfólio com múltiplos cenários
- **24 PMEs fictícias**, em setores como distribuição, varejo, saúde, energia, alimentação, automotivo, educação, agronegócio, tecnologia, logística, indústria, construção e serviços.
- **18 recebíveis vencidos:** R$ 291.900.
- **6 recebíveis a vencer:** R$ 60.500.
- **Exposição total modelada:** R$ 352.400.
- **2 casos com contestação explícita** (conciliação antes de retomar cobrança).
- Cenário matemático de +5 p.p. sobre R$ 291.900 = **R$ 14.595**. Não é previsão, probabilidade de pagamento ou recuperação observada.

## 4. A solução — contexto, decisão e HITL
Demonstração: filtrar os 24 clientes por setor/perfil → abrir um recebível → ver persona, comportamento, contexto, vencimento, atraso e canais autorizados → gerar estratégia determinística → revisar cenários de caixa/risco → criar ou editar plano → aprovar/rejeitar localmente.  
Financeiro, Cobrança, Riscos, Insights, Planos, Dashboard e Relatórios leem o mesmo arquivo versionado data/demo_portfolio.json. Configurações mantém importações CSV adicionais separadas até haver chave de identidade e conciliação aprovadas.

## 5. Como foi construído — fonte única, IA e cálculo
- Frontend web responsivo (HTML/CSS/JS), Python serverless, Vercel.
- data/demo_portfolio.json é a fonte canônica versionada; o frontend a carrega antes de renderizar e APIs Python de agente/cobrança leem o mesmo dataset.
- Cálculos de exposição, aging, cobertura, ranking, risco operacional e cenários são determinísticos e testáveis.
- Responses API / Function Calling quando configurado; fallback deterministic-demo identificado.
- Canais são filtrados por permissão/consentimento declarados no dataset; mensagens ficam em rascunho e não são enviadas.

## 6. Evidência, métricas e guardrails
Evidência desta versão: 24 perfis com IDs únicos, dados contextuais e títulos reconciliáveis; testes de integridade e regressão cobrem a fonte compartilhada e estratégias consent-aware. A contagem final de testes e o Preview devem ser atualizados conforme a execução CI deste branch.  
Não há clientes reais, telemetria de adoção, resultado de recuperação conciliado ou ROI real. North Star para piloto: carteiras elegíveis com ao menos uma ação aprovada e resultado conciliado na janela, monitorando reclamações, opt-out e contatos indevidos.  
Dados sintéticos; sem bureau privado; sem envio, pagamento, negativação, contratação ou alteração cadastral.

## 7. Benchmark — onde o X compete e onde deve complementar
O mercado tem bureaus (Serasa Experian, SPC Brasil, Equifax BoaVista e Quod), ERPs financeiros (Conta Azul, Omie, Nibo) e plataformas de cobrança/pagamento (Asaas).  
A ameaça mais próxima é o agente de IA do **Serasa Recupera**, anunciado em 03/12/2026, que recomenda cobrança amigável ou negativação a partir do Score e dos dados da dívida. Portanto, recomendar cobrança com IA não é diferencial exclusivo.  
A posição proposta do X é a camada de decisão operacional transversal: relaciona contexto setorial/persona, contestação, vencimentos, caixa, risco interno e plano com HITL. É uma hipótese de posicionamento; não há comparação prática ou superioridade medida. O X pode complementar bureaus e ERPs por conectores homologados, não substituí-los.

## 8. Próximos passos — demonstrar, medir e integrar
1. Revisar Preview e executar E2E/browser com 24 clientes e cenários: recorrência, contestação, vencimento futuro, concentração, repasse e sazonalidade.
2. Validar com PMEs e medir baseline: tempo até ação, retorno, promessas, recebimento conciliado, reclamações e opt-out.
3. Pilotar integração somente leitura com um ERP e, se contratado/autorizado, sinais de bureau; criar tenant, RBAC, auditoria e consentimento.
4. Reavaliar autonomia somente após qualidade de dados, explicabilidade e resultado conciliado.
  
**Recomendação:** avançar para piloto controlado; não promover para produção nem ampliar autonomia até aprovação do Product Owner e evidências de usuário real.  
**Nota:** o benchmark é documental, baseado em fontes públicas dos fornecedores; a autoavaliação de nota não é oficial nem garante avaliação da banca.
