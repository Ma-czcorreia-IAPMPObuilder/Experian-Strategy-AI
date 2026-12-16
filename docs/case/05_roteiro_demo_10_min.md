# Roteiro de demonstração — carteira de 24 PMEs (10 minutos)

**Objetivo:** demonstrar que a mesma base de 24 empresas alimenta as páginas e produz diferentes estratégias com explicabilidade, consentimento e HITL.

## Preparação antes da banca
- Abrir o Preview aprovado e conferir se /data/demo_portfolio.json responde.
- Limpar filtros e usar perfis da base versionada. Não importar dados reais.
- Confirmar que a API está em openai-responses-tool-calling ou, se indisponível, declarar deterministic-demo.
- Separar os cenários abaixo. Todos são fictícios.

## 0:00–1:00 | Enquadramento
Abrir Tela Inicial. Explicar o problema: o atraso é consequência de contextos diversos. X conecta carteira, caixa, risco e planos. Informar que a base tem 24 PMEs sintéticas e não contém dados privados de bureau.

## 1:00–2:00 | Cockpit e caixa
Mostrar os oito painéis do Dashboard. Abrir Financeiro:
- Caixa inicial agregado sintético: R$ 82 mil.
- Obrigações de curto prazo: R$ 98 mil.
- Saídas operacionais 30 dias: R$ 145 mil.
- Recebíveis vencidos: R$ 291,9 mil; a vencer: R$ 60,5 mil.
Explicar que o caixa agregado é uma premissa da PME fictícia de referência, separada das identidades dos 24 compradores.

## 2:00–4:30 | Cobrança com cenários contrastantes
Abrir Cobrança e Recebíveis:
1. **R-003 Gama Materiais:** contestação documental; conciliar antes de insistir na cobrança.
2. **R-008 Solar Verde Energia:** título a vencer; prevenção, não cobrança de atraso.
3. **R-012 Agro Campo Sul:** ciclo ligado à safra e atraso prolongado; confirmar evento operacional e fluxo de caixa.
4. **R-017 Metalúrgica Vale:** contestação técnica e atraso severo; revisão de documentação e aceite.
5. **R-009 Café Aurora:** MEI, baixo tíquete, comportamento pontual; abordagem simples se e quando aplicável.
Aplicar filtro por setor/perfil. Mostrar que cada estratégia respeita canal e consentimento no dataset.

## 4:30–5:30 | Risco e Insights
Abrir Análises de Riscos e explicar índice operacional: atraso (até 40), exposição (até 20), concentração (até 30) e sinal adicional de contestação (até 10). Mostrar fatores e plano de mitigação. Reforçar que não é score de bureau ou PD calibrada. Abrir Insights e mostrar hipóteses derivadas da base, não ROI realizado.

## 5:30–6:30 | Planos e HITL
Abrir Planos de Ações. Mostrar planos gerados da carteira: exposição/atrasos, contestação, vencimentos a vencer e concentração. Editar responsável/prazo; demonstrar aprovar/rejeitar localmente. Nenhum efeito externo ocorre.

## 6:30–7:30 | Relatórios
Abrir Relatórios:
- 24 PMEs e 18/6 vencidos/a vencer.
- Aging somente sobre títulos vencidos.
- Exposição por setor/cliente, risco via riskSignal(), cenários de caixa e planos.
- Exportar CSV e imprimir/salvar PDF.
Verificar que o relatório bate com Financeiro e Cobrança.

## 7:30–8:30 | Configurações e qualidade
Abrir Configurações:
- Mostrar base versionada de 24 PMEs.
- Explicar que CSV adicional é armazenado separadamente no navegador; não se mistura automaticamente à carteira financeira.
- ERP PME Demo é simulação. Não existe conexão real a ERP/CRM/SQL nesta versão.

## 8:30–9:30 | Benchmark
Explicar a paisagem: bureaus (Serasa, SPC, Equifax/BoaVista e Quod), ERPs (Conta Azul, Omie e Nibo) e cobrança/pagamentos (Asaas). Serasa Recupera já anunciou agente de IA para recomendar cobrança amigável ou negativação. Diferencial proposto do X: visão operacional entre caixa, recebíveis, contexto, riscos e planos, com HITL — hipótese a provar no piloto.

## 9:30–10:00 | Fechamento
X entende e organiza; código calcula; responsável decide. Próximo gate: revisão de Preview, E2E, discovery, piloto e integração autorizada. Produção somente após aprovação explícita.

### Plano de contingência
- Base indisponível: não substituir por valores fixos; mostrar o erro e interromper a demo de dados.
- OpenAI indisponível: usar fallback local e declarar deterministic-demo.
- BCB/SGS indisponível: mostrar aviso, não inventar taxa.
- Browser não permite impressão/download: continuar exibindo o relatório; não declarar arquivo gerado.
