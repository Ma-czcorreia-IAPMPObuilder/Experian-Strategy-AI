# Release — carteira unificada de 24 PMEs, benchmark e relatórios (branch de revisão)

## Escopo
- Fonte canônica data/demo_portfolio.json com 24 PMEs sintéticas, personas, contexto, comportamento, perfis fictícios, consentimento e recebíveis.
- Dashboard, Financeiro, Cobrança, Riscos, Insights, Planos e Relatórios alinhados ao mesmo dataset.
- Backend de agente e estratégia de cobrança lê o mesmo JSON.
- Cobrança distingue atraso, contestação e vencimento futuro; canais respeitam permissões e consentimento modelados.
- Financeiro e relatórios calculam exposição, aging e caixa dinamicamente.
- Configurações mantém importações CSV adicionais em cadastro local separado.
- Benchmark competitivo documenta bureaus, ERPs e plataformas de cobrança e posicionamento proposto do X.
- Pitch, roteiro, Q&A, scorecard, checklist e pacote completo atualizados.

## Totais de referência — amostra sintética
- 24 empresas.
- 18 recebíveis vencidos, R$ 291.900.
- 6 recebíveis a vencer, R$ 60.500.
- Total modelado R$ 352.400.
- Caixa agregado hipotético: R$ 82.000; obrigações: R$ 98.000; saídas operacionais de 30 dias: R$ 145.000.

## Limites
- Todos os registros e scores são fictícios; não há dados privados de Serasa Experian, SPC, Quod ou Equifax.
- Não consulta, envia, paga, contrata, negativa ou altera dado externo.
- CSV adicional fica no localStorage e não se mistura à carteira principal.
- ERP PME Demo é simulado, sem conectores reais.
- Score/rating sintéticos e índice operacional não são modelos validados.
- Benchmark é documental, com base em fontes públicas de fornecedores; não inclui testes de produto, preço ou resultados independentes.

## Validação e publicação
Registrar apenas resultados do CI e Preview deste branch/commit. Smoke HTTP, E2E/browser e voz em dispositivos físicos precisam ser executados e comprovados antes do merge. Produção permanece inalterada até aprovação explícita do Product Owner.
