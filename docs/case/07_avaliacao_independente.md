# Avaliação independente indicativa — simulação de banca

**Natureza:** autoavaliação estruturada pelos critérios do desafio. Não é parecer, nota ou garantia da Serasa Experian.

## Scorecard indicativo após a release executiva anterior

| Critério oficial | Peso | Autoavaliação indicativa | Evidência e ressalva |
|---|---:|---:|---|
| Problema e visão de produto | 25 | 24 | Dor de cobrança/caixa, persona, hipótese e North Star definidos; entrevistas e sizing precisam ser validados. |
| Solução agêntica e IA | 25 | 22 | Tool calling, ferramentas allowlisted, cálculos determinísticos e HITL; chamada real ao modelo depende de chave/quota e não deve ser confundida com mocks ou demo. |
| Execução e qualidade técnica | 20 | 18 | Web app publicado, backend Python, endpoints, 52 testes automatizados anteriores, py_compile e Node check; E2E visual ainda pendente. |
| Confiabilidade, segurança e escala | 15 | 14 | Dados sintéticos, sem side effects, secrets server-side e fallback; faltam tenant/SSO/RBAC/auditoria e persistência corporativa. |
| Comunicação e processo | 15 | 14 | Pitch, demo, Q&A, arquitetura e checklist; atualizar materiais e validar com usuários. |
| **Total** | **100** | **92/100** | **Potencial autoavaliado, sujeito à banca e às evidências pendentes.** |

## Atualização desta branch — Relatórios e Configurações

A implementação adiciona:
- Relatório integrado aos estados financeiros, carteira de recebíveis e planos.
- Exportação CSV e impressão / salvar como PDF.
- Importação CSV em duas etapas, prévia e confirmação.
- Deduplicação por documento, ID externo + origem e e-mail + nome.
- Tratamento conservador de conflitos e sincronização ERP somente simulada.
- Avisos claros sobre armazenamento local e pré-requisitos de uma integração real.

Estes itens só devem entrar no scorecard de execução após testes automatizados, Preview e smoke test. Não aumentar a nota apenas pela existência de código.

## Principais críticas que a banca pode levantar

1. Não há entrevistas nem piloto com PME; evidência de dor vem do briefing do desafio e da hipótese.
2. O sizing de mercado e adoção é hipótese; fonte e recorte precisam de confirmação antes de decisão comercial.
3. O exemplo de recuperação incremental é matemática sobre dados sintéticos, não receita ou recuperação observada.
4. Score, rating e índice operacional não são produtos oficiais Serasa Experian, nem modelos estatísticos validados.
5. Crédito simulado não inclui CET, IOF, tarifas, seguros ou garantias.
6. O cadastro importado fica no navegador; não há sincronização multi-tenant.
7. ERP PME Demo não é conexão real a banco, ERP ou CRM.
8. A API BCB/SGS retornou 503 bcb_unavailable na última validação de produção conhecida.
9. E2E em browser e voz em dispositivos reais permanecem pendentes.

## O que sustenta uma avaliação acima de 90

- Demonstrar o fluxo completo e explicar exatamente o que é real, sintético e simulado.
- Executar Preview/E2E nas jornadas de chat, cobrança, plano, relatório, importação e deduplicação.
- Apresentar evidência de chamada real a modelo somente se ocorrer no ambiente autorizado; não usar teste mock como prova.
- Medir baseline com PME real, com consentimento e desenho de piloto.
- Migrar persistência e conectores para arquitetura multi-tenant com controles LGPD e auditoria.
- Manter transparência sobre indisponibilidade de APIs e ausência de side effects.

**Conclusão:** recomendar evolução para piloto controlado, não escala irrestrita. O scorecard 92/100 é autoavaliação indicativa, não nota oficial nem garantia de aprovação.
