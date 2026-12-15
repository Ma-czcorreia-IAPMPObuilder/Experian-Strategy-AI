# Case — Experian Strategy AI

Este diretório reúne os materiais organizados para avaliação do desafio técnico. O produto é um protótipo independente e demonstrativo, não uma funcionalidade oficial ou homologada da Serasa Experian.

## Entregáveis principais
1. [Documento de Produto](01_documento_produto.md) — dor, persona, sizing, impacto, hipótese, métricas e escopo.
2. [Visão de Escala](02_visao_de_escala.md) — arquitetura, LGPD, segurança, qualidade, custo e observabilidade.
3. [Registro de Uso de IA](03_registro_de_uso_ia.md) — onde a IA foi usada, decisões humanas, validações e limitações.
4. [Pitch em 8 slides](04_pitch_8_slides.md) — roteiro completo na ordem do desafio.
5. [Roteiro de Demonstração](05_roteiro_demo_10_min.md) — sequência de 10 minutos para a banca.
6. [Perguntas e Respostas](06_perguntas_da_banca.md) — preparação técnica e de produto.
7. [Avaliação Independente Indicativa](07_avaliacao_independente.md) — scorecard, evidências, lacunas e plano para superar 90 pontos.
8. [Arquitetura e Guardrails](08_arquitetura_e_guardrails.md) — desenho do MVP e evolução segura.
9. [Checklist de Entrega](09_checklist_de_entrega.md) — validações e estado da publicação.

## Dados e integridade
- Carteira, score, rating, perfil, comportamento e custos de cobrança são sintéticos.
- Score de pagamento e rating sintéticos não equivalem ao Serasa Score nem ao Rating Experian.
- Nenhuma consulta a bases privadas Serasa Experian é feita por este case.
- O agente prepara análise, simulação, mensagem e plano; não envia WhatsApp/e-mail/SMS, realiza pagamentos ou altera cadastros.
- Qualquer ação externa futura exige integração autorizada, base legal, consentimento aplicável e aprovação humana (HITL).

## Como executar
A aplicação e as funções serverless estão na raiz do repositório. Siga o [README principal](../../README.md). O caminho `simulador_local` não existe na branch `main` atual.

## Atualização 15/12/2026 — orientação financeira e risco
Esta release amplia Financeiro e Análises de Riscos. Consulte docs/product/FINANCEIRO_E_RISCO_EXPLICAVEIS.md para fórmulas, premissas, limites e exemplos. Taxas, fluxos, clientes e sinais de risco são sintéticos. O Preview deve ser validado antes de qualquer promoção.

## Atualização — cockpit executivo
A demonstração começa na Tela Inicial. O cockpit consolida caixa, clientes/recebíveis, risco prioritário, crédito, planos, decisões pendentes, integrações e governança. Cada painel leva à página lateral de detalhe. Visibilidade e ordem são personalizáveis; preferências salvas localmente. Indicadores do protótipo continuam sintéticos e não executam ações externas.
