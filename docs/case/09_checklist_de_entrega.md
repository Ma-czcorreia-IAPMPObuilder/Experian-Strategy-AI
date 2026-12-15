# Checklist de Entrega — release para revisão

## Implementação
- [x] Tela Cobrança e Recebíveis com simulação por recebível.
- [x] Criticidade, score/rating/perfil sintéticos, canais elegíveis e recomendação explicável.
- [x] Régua de cobrança e estimativa de custo por etapa/canal.
- [x] Mensagem consultiva preparada, nunca enviada.
- [x] Voz em segmentos curtos, fila serializada, pt-BR, parar fala e tratamento de erro.
- [x] Padronização de “corte de análise”.
- [x] Materiais do case e scorecard indicativo.

## Evidências técnicas (preencher após execução)
- Testes unitários: PASSOU — 40/40.
- Compilação Python: PASSOU — `python -m py_compile server.py api/*.py tests/*.py`.
- Sintaxe JavaScript: PASSOU — `node --check /tmp/index-inline.js`.
- Vercel Preview: READY — commit 5cf7c9b, URL registrada no PR.
- Smoke test da página, health check e endpoint de estratégia: PENDENTE.
- Logs de runtime: checagem final após smoke tests; erro inicial de importação resolvido na release. 
- Teste de fala em iOS/Android reais: NÃO EXECUTADO.

## Segurança
- Dados e perfis de cobrança são sintéticos.
- Sem consulta a bureau privado.
- Sem envio de mensagens ou ações externas.
- Sem tokens no Git.

## Aprovação
- PR para revisão: a ser criado; produção não promovida.
- Produção: BLOQUEADA ATÉ APROVAÇÃO EXPLÍCITA DO PRODUCT OWNER.
## Itens desta release candidata
- [x] Financeiro com saúde financeira, projeção de caixa e concentração.
- [x] Comparador de crédito Price com taxas fictícias e exclusões de CET/IOF/tarifas.
- [x] Guia educativo de hipóteses de negativa e plano de melhoria.
- [x] Análises de Riscos por cliente com fatores, mitigação e cenários qualitativos.
- [x] Fallback BCB/SGS com CTA para Integrações.
- [x] Voz do X com pitch 0,92 e rate 0,94.
- [x] Documentos do case e jornada atualizados.
- [ ] Executar suíte no commit da branch.
- [ ] Executar py_compile e node --check do script inline.
- [x] Preview Vercel publicado e build READY; logs consultados sem registros na janela de 30 min; smoke HTTP dos endpoints ainda pendente.
- [ ] Verificar navegação mobile e voz em iOS/Android físicos.
- [ ] Aprovação explícita antes do merge e produção.
## Evidência atual do Preview
- PR #9 aberto, aguardando revisão.
- Deployment READY: https://experian-strategy-nx800ck64-ma-czcorreia-iapmpo-builder.vercel.app
- Build concluído; aviso de submódulo Git não bloqueante.
- Runtime logs sem registros e nenhuma ocorrência agregada de erro na janela consultada de 30 min.
- Testes automatizados, py_compile, node --check, smoke HTTP e teste de voz física continuam pendentes.


## Evidências finais — Preview 15/12/2026
- [x] Vercel Preview READY: https://experian-strategy-7ngu8mrou-ma-czcorreia-iapmpo-builder.vercel.app
- [x] 46/46 testes automatizados passaram.
- [x] Python py_compile passou.
- [x] Node --check do JavaScript inline passou.
- [x] Smoke HTTP: home 200; health 200; POST collections 200; POST agent demo 200.
- [x] BCB/SGS falhou com bcb_future_date e bloqueou observação futura; fallback UI/CTA para Integrações verificados estaticamente.
- [x] Runtime sem registros nem grupos de erro na janela consultada.
- [ ] E2E de interação em navegador e validação visual mobile em dispositivos reais.
- [ ] Teste de voz em iOS/Android físicos.
- [ ] Aprovação explícita do Product Owner; merge e produção continuam bloqueados.

## Tela Inicial — cockpit executivo
- [x] Tela inicial padrão com oito widgets.
- [x] Indicadores, orientação e links para as páginas laterais de detalhe.
- [x] Personalização de visibilidade, ordenação e restauração do padrão.
- [x] Preferências salvas localmente.
- [x] Atualização sob demanda de backend e BCB/SGS.
- [x] README, changelog, jornada, one-pager, pitch, demo, Q&A, avaliação e arquitetura atualizados.
- [x] Seis testes específicos de regressão do dashboard; suíte total anterior 52/52.
- [ ] Reexecutar a suíte e sintaxe após separar assets JS/CSS.
- [ ] Preview deste commit e smoke HTTP.
- [ ] Merge e promoção para produção; confirmar domínio, endpoints e logs.
- [ ] E2E visual em navegador interativo e validação em dispositivos reais.


## Evidências do Preview PR #10
- [x] Preview READY: https://experian-strategy-fte4k5dbz-ma-czcorreia-iapmpo-builder.vercel.app
- [x] Assets JS/CSS do cockpit retornaram HTTP 200.
- [x] Home HTTP 200; health 200; POST collections 200; POST agent demo 200.
- [x] 52/52 testes automatizados, py_compile e Node --check dos dois scripts.
- [x] Estratégia de cobrança sem envio e com aprovação humana obrigatória.
- [x] Nenhum grupo de erro de runtime.
- [ ] Teste E2E visual em browser interativo e homologação em dispositivos móveis.
- [ ] Merge PR #10 e promoção para produção.


## Publicação final — produção 15/12/2026
- [x] PR #9 mesclado e publicado.
- [x] PR #10 mesclado e publicado.
- [x] Produção Vercel READY: dpl_2agfvhcub5bKmCFVL3wQ8qFy8Unm.
- [x] Domínio oficial: https://experian-strategy-ai.vercel.app/
- [x] Home e assets do dashboard HTTP 200.
- [x] /api/health 200; /api/collections 200; /api/agent demo 200.
- [x] 52/52 testes automatizados, py_compile e node --check.
- [x] Logs de runtime consultados sem grupos de erro.
- [x] BCB/SGS indisponível 503 bcb_unavailable; fallback mantido e documentado.
- [ ] E2E visual em navegador interativo e homologação em dispositivos iOS/Android físicos.
