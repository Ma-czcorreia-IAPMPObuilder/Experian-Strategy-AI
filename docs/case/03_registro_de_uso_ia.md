# Registro de Uso de IA — Experian Strategy AI

## Uso no desenvolvimento
- Assistente de IA foi utilizado para gerar e revisar estrutura de frontend, documentação, testes e código de integração.
- Foram preparados prompts para revisão de UX mobile, padronização de linguagem, arquitetura do agente, regras determinísticas e segurança.
- As respostas foram tratadas como sugestões: contratos de API, cálculos, rotas, textos e testes foram revisados e executados no repositório.
- Não foram enviados dados reais de clientes ou segredos ao prompt.

## Uso de IA na aplicação
- OpenAI Responses API com tool calling, quando a chave e o modelo estão configurados no ambiente.
- Ferramentas determinísticas: priorização, simulação de impacto, rascunho, plano de acompanhamento e estratégia sintética de cobrança.
- A API de estratégia de cobrança é determinística e usa perfis sintéticos; não utiliza o modelo para calcular score, rating ou custo.

## Decisões humanas e correções
- Score, rating, comportamento, canais e custos foram marcados como sintéticos; não são apresentados como dados Serasa Experian reais.
- Cálculo de exposição e custos fica fora do LLM.
- Mensagens são rascunhos; nenhuma mensagem é disparada.
- Correções de voz e grafia foram acompanhadas por testes estáticos e validação em Preview. A voz efetiva depende do mecanismo e das vozes instaladas no navegador/dispositivo.

## Verificações e limites
- Testes unitários e smoke tests ficam registrados no checklist da release.
- Testes mock de tool calling não provam conectividade real com OpenAI.
- Validação sintética não prova qualidade preditiva de crédito, score ou comportamento.
- Qualidade acústica e permissões de microfone precisam ser verificadas nos aparelhos móveis-alvo.

## Uso de IA e cálculos determinísticos — evolução financeira
Cenário de caixa, prestação Price e índice operacional são determinísticos, mostram premissas e usam dados artificiais. A IA pode explicar cenários e estruturar perguntas/ações, sem decidir concessão, recusa, limite, cobrança ou contratação. A explicação de negativa é educativa e depende de hipótese escolhida pelo usuário; somente o credor confirma o motivo efetivo.

## Uso de IA na Tela Inicial
Os resumos, cobertura de liquidez, ordenação de recebíveis, índice operacional de risco, contagem de ações/recomendações e orientações dos widgets são determinísticos. Não são fatos inventados pelo LLM. O status do backend/BCB é consultado nos endpoints existentes. A IA não aprova ações, contrata crédito ou altera limites; CTAs direcionam o usuário para análise e decisão humana.


## Uso de IA na release de Relatórios/Configurações
IA foi usada como apoio à especificação, geração/revisão de código, documentação, pitch e materiais. A deduplicação é regra determinística no frontend, não uma inferência de LLM. A pessoa usuária confirma a importação; conflitos são sinalizados e não mesclados silenciosamente. ERP Demo não acessa sistemas reais.


## Uso de IA e dados na versão de 24 PMEs
A geração da estrutura de teste e dos textos de contexto/perfil foi apoiada por IA, mas o JSON é versionado e determinístico. O frontend e APIs carregam os mesmos registros; somas, ranking, aging, risco operacional e custos são calculados por código. O modelo conversacional não inventa cliente, saldo ou score nem substitui o dataset. O comportamento de consentimento usa flags sintéticas de cada registro para limitar canais demonstrativos.

## Benchmark e decisões de produto apoiadas por pesquisa externa
A pesquisa pública de mercado foi usada para identificar categorias/players e corrigir posicionamento: o agente do Serasa Recupera anunciado em 03/12/2026 já recomenda cobrança amigável ou negativação. A decisão foi não reivindicar “IA de cobrança” como diferencial exclusivo e enfatizar a camada operacional transversal (caixa + contexto + recebíveis + risco + planos). A pesquisa não inclui testes práticos nem prova de superioridade.

## Limites da avaliação
Não houve entrevistas com clientes, teste de qualidade em dados reais, calibração estatística de risco, benchmark prático, custo de modelo observado, recuperação conciliada ou ROI. Esses itens ficam como discovery/piloto, não como resultado atribuído à IA.
