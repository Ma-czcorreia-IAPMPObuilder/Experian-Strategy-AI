# Perguntas da banca — respostas preparadas (versão 24 PMEs + benchmark)

## Produto e mercado

**1. Qual dor foi escolhida e por quê?**  
A PME precisa decidir quem tratar primeiro e por quê, mas o atraso pode decorrer de recorrência, sazonalidade, glosa, aceite, contestação ou vencimento futuro. Uma régua uniforme pode prejudicar relacionamento e não resolver a causa.

**2. O que existe na amostra de 24 empresas?**  
Vinte e quatro PMEs fictícias com IDs estáveis, setor, porte, persona, região, contexto operacional, comportamento de pagamento sintético, perfil/score/rating fictícios e um recebível associado. Há 18 títulos vencidos (R$ 291,9 mil) e seis a vencer (R$ 60,5 mil), totalizando R$ 352,4 mil. Não são clientes reais nem registros Serasa.

**3. Quais cenários podem ser demonstrados?**  
Atraso recorrente, atraso pontual, contestação documental/técnica, vencimento futuro, repasse/glosa, safra, concentração, ciclo de aceite, tíquete baixo e relacionamento recorrente.

**4. O que diferencia o X do mercado?**  
Bureaus como Serasa Experian, SPC, Equifax/BoaVista e Quod oferecem inteligência de crédito/risco; ERPs como Conta Azul, Omie e Nibo suportam contas a receber e cobrança; Asaas oferece infraestrutura de cobrança/pagamento. A Serasa Experian anunciou em 03/12/2026 um agente de IA no Serasa Recupera que recomenda cobrança amigável ou negativação usando Score e dados da dívida. Logo, recomendar cobrança por IA não é exclusividade. A hipótese do X é ligar contexto da PME, caixa, carteira, risco operacional e planos revisáveis numa camada de decisão transversal. Isso precisa ser validado com usuários e benchmark prático.

**5. O X é um produto oficial Serasa Experian ou substitui o Serasa Recupera?**  
Não. Este case é demonstrativo e independente, sem acesso a bases privadas ou sistemas internos. O posicionamento proposto é complementaridade: camada de decisão operacional que poderia orquestrar sistemas autorizados, não substituir bureau, ERP ou motor de cobrança.

**6. Qual é a evidência de valor comercial?**  
Ainda não existe recuperação conciliada, entrevistas com clientes, baseline, telemetria ou ROI real. A entrega prova coerência da amostra, fluxo, regras, explicabilidade e guardrails. É necessário discovery e piloto.

## Dados, IA e arquitetura

**7. Como garantem que todas as páginas usem a mesma base?**  
O arquivo versionado data/demo_portfolio.json é a fonte canônica. Frontend carrega o arquivo antes de renderizar; endpoints Python de cobrança e agente leem o mesmo JSON. Dashboard, Financeiro, Recebíveis, Riscos, Insights, Planos e Relatórios derivam seus indicadores dessa fonte. A validação checa pelo menos 20 registros e IDs únicos.

**8. A base tem dados pessoais?**  
Não. Nomes empresariais são fictícios; não há CNPJ, CPF, e-mail, telefone ou endereço no dataset versionado. Score de pagamento e rating são fictícios e não equivalem a Serasa Score ou Rating Experian.

**9. Onde a IA decide e onde o código decide?**  
O modelo interpreta linguagem, escolhe ferramentas allowlisted e explica. Código determinístico carrega os registros, filtra consentimento, calcula ranking, caixa, custos, aging e heurística operacional. A IA não inventa valores financeiros nem executa ações externas.

**10. O Tool Calling foi testado com modelo real?**  
Testes automatizados usam mocks. A chamada real precisa ser validada no Preview autorizado com chave e quota, e o modo deve indicar openai-responses-tool-calling. Não confundir CI/mock com evidência de chamada real.

**11. O índice de risco é um score de crédito?**  
Não. É uma heurística operacional sintética: atraso até 40 pontos, exposição até 20, concentração até 30 e contestação como sinal adicional até 10. Não é Serasa Score, PD calibrada, perda esperada ou base única para decisão adversa.

**12. Como evitam cobrança indevida?**  
O sistema distingue título vencido de futuro, identifica contestação e filtra canais por permissão e consentimento no dataset. A régua é rascunho e exige revisão humana. Nenhum contato é enviado.

## Concorrentes e diferenciação

**13. Quais são os principais players?**  
Bureaus: Serasa Experian, SPC Brasil, Equifax/BoaVista e Quod. ERPs/gestão financeira: Conta Azul, Omie e Nibo. Cobrança/pagamentos: Asaas. O benchmark documenta capacidades públicas e fontes oficiais; não é uma avaliação comparativa prática de qualidade ou preço.

**14. O agente de IA do Serasa Recupera não é um concorrente direto?**  
Sim, é o comparável mais próximo na recomendação de estratégia de cobrança. Foi anunciado em 3 de dezembro de 2026. Isso exige posicionar o X além de “IA para cobrar”: caixa, contexto setorial, contestação, vencimentos, risco operacional, planos e decisão supervisionada. O X deve procurar complementaridade e integração, não alegar superioridade não demonstrada.

## Segurança, integração e governança

**15. O ERP já está conectado?**  
Não. ERP PME Demo simula sincronização local. A fonte canônica é JSON versionado e CSV adicional fica num registro separado no navegador. Conectar ERP/bureau requer API/OAuth contratada, autorização, backend, tenant, auditoria e contrato de dados.

**16. O que acontece depois de aprovar um plano?**  
O protótipo registra decisão local. Não envia mensagem, não paga, não negativa, não altera cadastro e não contrata crédito. Execução futura exige alçada, autenticação, consentimento, idempotência e auditoria.

**17. Como é preservada a LGPD?**  
A amostra da aplicação é sintética e não contém identificadores ou contatos pessoais. Piloto real precisa finalidade/base legal, minimização, segregação por empresa, RBAC, criptografia, retenção, log redigido e direitos dos titulares. Não inserir dados reais na demo.

## Execução e evolução

**18. Como provarão o valor?**  
Discovery com 5–10 PMEs, baseline de tempo/atraso, piloto controlado, resultado de recebimento conciliado e guardrails de reclamação/opt-out. North Star: carteiras elegíveis com ao menos uma ação aprovada e resultado conciliado dentro da janela.

**19. A nota acima de 90 é garantida?**  
Não. O scorecard é autoavaliação independente. A banca define a nota oficial. Acima de 90 requer evidência técnica, experiência E2E, benchmark defensável e validação com usuários.

**20. O que falta antes de produção?**  
CI e Preview desta branch; E2E visual dos filtros, APIs e cenários; validação de acessibilidade/mobile/voz; revisão humana de segurança; discovery e piloto; integração autorizada e multi-tenant. Produção exige aprovação explícita do Product Owner.


## Comercialização, monetização e escala pela Serasa Experian

**21. Quem vende e quem paga pelo X?**  
O modelo proposto é B2B2SMB: Serasa Experian comercializa, contrata, fatura e opera o relacionamento; a PME contrata por CNPJ/tenant e usa a solução. A distribuição deve priorizar o ecossistema Serasa Empresas, sem duplicar Descomplica ou Serasa Recupera. Precisa de aprovação do Product Line Owner.

**22. Qual será o modelo de preço?**  
Ainda não existe preço aprovado para o X. A hipótese a testar é assinatura por CNPJ + franquia de Tarefas Qualificadas X (TQX) + pacotes pré-pagos opcionais. Excedente pós-pago só com opt-in e teto de gasto. O preço precisa passar por pesquisa de willingness-to-pay, custo por tarefa, margem, CAC payback e análise de canibalização do portfólio Serasa.

**23. Como será a bilhetagem e o billing?**  
O backend gera eventos com tenant pseudonimizado, SKU, idempotency key, tarefa, status, quantidade, provider/model/version, tokens retornados, duração, custo e reason billable. Um ledger append-only deduplica; o rating engine aplica franquia/tabela de preços; invoice preview precede faturamento; billing/ERP/PSP corporativo homologado emite cobrança e fiscal; reconciliação compara eventos, invoice e pagamento. O protótipo atual não implementa esse fluxo nem cobra clientes.

**24. Como controlar custo e uso de IA?**  
Instrumentar tokens input/output/cache/reasoning retornados, tools, retries, storage, egress, dados externos e infraestrutura; atribuir custo por tenant, tarefa bem-sucedida, plano e modelo. Usar OpenTelemetry/GenAI traces, budgets, rate limits, alertas 50/80/100%, circuit breaker e FinOps. Token é unidade de custo técnico, não unidade de faturamento transparente à PME.

**25. Como MLOps/LLMOps garantem qualidade?**  
Versionar datasets, features, modelos, prompts, ferramentas e eval sets. Executar avaliação offline, shadow, canary e rollout gradual; medir factualidade, groundedness, task success, tool calling, latência, fallback, custo, drift e vieses. Ter rollback por versão, revisão humana, red team e quality gates por classe de risco.

**26. Como controlar cancelamento e expansão?**  
Medir churn voluntário/involuntário, motivo, downgrade/pausa, reativação, GRR/NRR, attach rate, expansão MRR, uso de franquia, suporte e valor conciliado. Customer Success atua com playbook de adoção e recuperação de conta sem dark patterns. Cancelamento encerra entitlement e cobrança na data contratual, concilia o período, revoga acessos e aplica retenção/apagamento de dados conforme política.

**27. O produto já está pronto para cobrar uma PME?**  
Não. A aba Comercial & Billing é blueprint e simulador local. Não há metering multi-tenant, usage ledger, invoice, PSP/ERP, emissão fiscal, dunning ou cancelamento operacional. O Go Live financeiro depende de integração corporativa, homologação em sandbox, Financeiro/Pricing, Fiscal/Jurídico, Segurança/Privacidade e Tecnologia aprovarem os gates descritos em docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md.

