# Perguntas da Banca — respostas preparadas

## Produto e mercado

**1. Qual dor foi escolhida e por quê?**  
A PME convive com recebíveis atrasados e toma decisões de cobrança de forma fragmentada. O problema afeta o caixa, consome tempo e pode prejudicar o relacionamento. O recorte conecta cobrança à saúde financeira.

**2. O que diferencia a solução de um dashboard?**  
O dashboard informa; X interpreta a intenção, escolhe ferramentas permitidas, organiza simulações e prepara um plano com próximos passos. O usuário continua no controle.

**3. Qual é a evidência de valor?**  
A entrega prova fluxo e implementação, não impacto comercial causal. A hipótese precisa de entrevistas, baseline e piloto acompanhado. O exemplo de R$ 3.215 é um cálculo hipotético, não recuperação observada.

## IA e arquitetura

**4. Onde a IA decide e onde o código decide?**  
O modelo interpreta linguagem, seleciona ferramentas allowlisted e explica resultados. As regras determinísticas calculam priorização, valores e cenários financeiros. O modelo não deve inventar valores financeiros nem executar ações externas.

**5. O Tool Calling foi testado com modelo real?**  
Os testes automatizados usam mocks. O endpoint demonstra modo determinístico quando a chave/quota não está habilitada. Não se deve confundir teste de contrato, demo determinística e chamada real ao modelo.

**6. O que acontece quando a IA ou uma API falha?**  
Erros têm código rastreável, fallback explícito e orientação para revisão humana. A indisponibilidade do BCB/SGS é exibida, sem inventar taxa vigente.

## Segurança e governança

**7. Os dados são dados reais da Serasa Experian?**  
Não. A carteira, scores, ratings, perfis e custos são sintéticos. Não há consulta a bases privadas. A aplicação é protótipo independente, não produto oficial ou homologado da Serasa Experian.

**8. O que acontece após clicar em aprovar?**  
Nesta versão, a aprovação é registro local demonstrativo. Nenhuma mensagem, pagamento, contratação ou alteração cadastral é executada. Uma futura execução requer alçada, autenticação contextual, consentimento, idempotência, logs e auditoria.

**9. O índice de risco é um score de crédito?**  
Não. É uma heurística operacional explicável para demonstração. Não é score de bureau, PD calibrada, perda esperada nem base única para decisão adversa.

**10. Como é preservada a LGPD?**  
O protótipo usa dados sintéticos. O uso real precisa finalidade e base legal, minimização, retenção, tenant isolation, controle de acesso, auditoria, criptografia e fluxo de atendimento aos direitos do titular.

## Relatórios, dados e integração

**11. Como os relatórios garantem consistência entre abas?**  
Eles reutilizam o portfolio, financeSnapshot() e actionPlans usados pelas páginas de domínio. Assim, a leitura não cria uma segunda fonte de métricas nem recalcula valores com premissas diferentes.

**12. Como a importação evita clientes duplicados?**  
Normaliza documento, combina ID externo com origem, e usa e-mail + nome como chave adicional. Conflitos de nome ou identidade vão para revisão; a mesclagem só preenche campos vazios e não sobrescreve valores conflitantes automaticamente.

**13. O ERP já está conectado?**  
Não. ERP PME Demo simula sincronização com IDs externos estáveis e dados sintéticos no navegador. Conectar ERP ou banco real requer API/OAuth, backend, segredo protegido, tenant e auditoria.

**14. Onde os clientes importados ficam armazenados?**  
Nesta release demonstrativa, ficam no localStorage do navegador. Isso não é banco corporativo, não sincroniza entre dispositivos e não deve receber dados pessoais reais/confidenciais.

## Execução e evolução

**15. O que foi comprovado tecnicamente?**  
A release anterior teve 52 testes automatizados aprovados, compilação Python e validação de sintaxe JavaScript; smoke tests HTTP em produção. E2E visual em navegador e homologação física da voz permanecem pendentes. Os resultados desta nova branch precisam ser registrados após CI e Preview.

**16. O que falta antes de produção real?**  
E2E e usabilidade, conexão autenticada e multi-tenant, armazenamento seguro, auditoria, homologação dos conectores e piloto com baseline. A promoção da nova branch depende de aprovação explícita do Product Owner.

**17. A nota 92/100 é oficial?**  
Não. É autoavaliação independente indicativa, baseada em critérios do desafio. A banca atribui a nota oficial.
