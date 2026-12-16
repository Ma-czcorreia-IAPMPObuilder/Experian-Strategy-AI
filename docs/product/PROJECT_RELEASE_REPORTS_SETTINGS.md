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


## Validação da versão com 24 PMEs — 16/12/2026
- HEAD `8b296a1af2abc09ac48d74e0c1213a4b73aa5f13`; CI #49699336396 SUCESSO.
- 71/71 testes Python; compilação Python; Node check dashboard e script inline; geração do pacote e upload completos.
- Artifact ID 16955155927, tamanho 35.098.526 bytes, SHA256 `eecd271061910d377211fb412ff08524cd01c02d813bfbb427889bf9f568f7c0`.
- ZIP local verificado sem erro de integridade.
- Preview para HEAD final não criado: Vercel retornou 402 `api-deployments-free-per-day` por limite diário. Não foi realizado deploy alternativo.
- O Preview READY anterior da branch é do commit `f7045bb6...` e não inclui a última correção da conversa X; não considerar homologado.
- Smoke HTTP/E2E browser da HEAD não realizados; nenhum grupo de erro runtime foi encontrado na janela consultada.
- Produção, aliases, variáveis e Root Directory não foram alterados.
