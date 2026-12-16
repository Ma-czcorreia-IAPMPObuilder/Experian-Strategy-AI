# Pitch final — 8 slides para banca PM Tech Specialist IA

**História central:** da carteira à decisão, com X. A PME não precisa de mais um painel; precisa saber o que fazer primeiro. X prioriza recebíveis, simula cenários e prepara ações; a pessoa responsável revisa, ajusta ou rejeita.

## 1. Capa e resumo
**Experian Strategy AI**  
Copiloto financeiro e de cobrança para PMEs. Transforma uma carteira fragmentada em prioridades, cenários e planos de ação revisáveis.  
Mensagem-chave: menos tempo para preparar a régua; mais clareza para decidir com segurança.  
Status: aplicação publicada; dados sintéticos; HITL; sem ações externas.

## 2. A dor
Persona ilustrativa: proprietário, controller ou analista financeiro de PME com equipe enxuta. Recebíveis atrasados e controles dispersos entre ERP, planilhas e mensageria. A decisão manual combina valor, atraso e efeito no caixa com pouca rastreabilidade.  
Alternativas: ERP sem orientação contextual, planilhas, régua fixa e contato individual.  
Evidência: o briefing do desafio identifica cobrança como dor recorrente; a carteira apresentada é sintética. Entrevistas com PMEs ainda são necessárias.

## 3. Tamanho e impacto
Contexto de mercado e sizing devem aparecer separados de resultado medido. A referência de 24,1 milhões de pequenos negócios e a hipótese de alcance 5–10% são premissas citadas no material-base, a validar em fonte e discovery antes de uso comercial.  
Exemplo da demo: R$ 64,3 mil em recebíveis vencidos; hipótese matemática de +5 p.p. equivale a R$ 3.215 em 15 dias. É apenas cálculo ilustrativo, não previsão nem recuperação observada.  
Valor a validar: reduzir tempo até ação qualificada e melhorar regularização sem aumentar reclamações, contatos indevidos ou opt-out.

## 4. A solução
Demonstração ponta a ponta: pedido em texto/voz → X interpreta → escolhe ferramenta allowlisted → prioriza e simula → prepara recomendação e plano → pessoa responsável edita/aprova/rejeita.  
O cockpit inicial organiza oito módulos: caixa, clientes/recebíveis, risco, crédito, planos, decisões, integrações e governança.  
Financeiro, Riscos e Cobrança usam as mesmas estruturas demonstrativas. Relatórios consolida as fontes; Configurações importa CSV e oferece sincronização ERP simulada.  
Aplicação: https://experian-strategy-ai.vercel.app/

## 5. Como foi construído
Frontend web responsivo; Python serverless na Vercel; Responses API / Function Calling no caminho configurado; ferramentas locais allowlisted; cálculos determinísticos para ranking e finanças; APIs públicas BCB/SGS 432 e BrasilAPI.  
Quatro ferramentas: priorizar recebíveis; simular impacto no caixa; preparar rascunho de ação; criar follow-up local.  
O LLM interpreta intenção, orquestra ferramentas e explica; o código determina valores, prestações e custos.  
A chave fica no backend. O modo demo é determinístico e declarado. Testes mock não comprovam chamada real ao modelo.

## 6. Hipótese, métricas e aprendizados
North Star: percentual de carteiras elegíveis com ao menos uma ação aprovada e resultado conciliado na janela.  
Indicadores: tempo até plano; taxa de edição/aprovação/rejeição; custo por sessão; conclusão de ferramentas; regularização conciliada; reclamações e opt-out.  
Evidência técnica da release anterior: 52/52 testes automatizados, py_compile e Node check aprovados; smoke HTTP em produção; nenhum grupo de erro de runtime identificado no período consultado.  
Pendências: E2E interativo em navegador, homologação de voz em aparelhos e piloto com baseline real. BCB/SGS retornou 503 bcb_unavailable na última verificação conhecida.

## 7. Escala e riscos
Dados sintéticos; nenhuma consulta privada Serasa; nenhum envio, pagamento ou contratação. HITL e allowlist são obrigatórios.  
Para produção real: OIDC/OAuth, tenant isolation, RBAC, auditoria, retenção, cofre de segredos, qualidade de dados, evals, red team, monitoramento de custo/latência, contrato de conectores e governança LGPD.  
Importação desta branch: CSV no navegador e ERP Demo são locais e simulados; não são integração real. Dado real exige backend multi-tenant e homologação.

## 8. Próximos passos
1. Homologar Preview desta branch e executar E2E de Relatórios e Configurações.
2. Validar regras de deduplicação com arquivos de teste e conflitos controlados.
3. Entrevistar 5–10 PMEs, medir baseline e ajustar a North Star.
4. Integrar ERP/CRM reais por API/OAuth autorizada, com tenant e trilha de auditoria.
5. Fazer piloto controlado com dados autorizados, medir resultado conciliado e só então decidir autonomia por alçada.

**Recomendação:** evoluir para piloto controlado; não escalar autonomia antes de validar valor, dados e governança.  
**Nota:** qualquer scorecard independente é estimativa de autoavaliação; não representa nota oficial da Serasa Experian.
