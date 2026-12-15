# Perguntas da Banca — Respostas preparadas

**1. O score exibido é Serasa Score?**  
Não. É um indicador comportamental sintético criado para demonstrar a experiência. Não consulta bases privadas nem equivale ao Serasa Score ou Rating Experian. Uma integração real depende de produto, contrato, finalidade, base legal e homologação.

**2. Como a estratégia escolhe o canal?**  
Compara apenas canais elegíveis no perfil fictício, usando aderência sintética, preferência e custo unitário hipotético. O ranking é explicável. Não há telefone/e-mail real nem disparo.

**3. Como determina a régua?**  
Regras determinísticas ponderam dias em atraso, exposição, criticidade e contestação. Casos contestados priorizam resolução antes de insistir na cobrança.

**4. O LLM calcula score ou custo?**  
Não. Esses cálculos permanecem determinísticos e reproduzíveis. O LLM interpreta intenção, orquestra ferramentas permitidas e explica o resultado.

**5. O que impede envio indevido?**  
A release apenas prepara rascunhos. Não implementa ferramenta de envio. Uma evolução exigiria opt-in verificável, supressão, horário permitido, autenticação, idempotência, alçada e confirmação humana.

**6. Como mede valor?**  
Tempo de preparação, custo por contato efetivo, regularização conciliada, qualidade da recomendação, reclamações e opt-out, comparados com baseline/grupo de controle.

**7. Como escala para múltiplas PMEs?**  
Tenant isolation, RBAC, limites por tenant, conectores via API/MCP, auditoria, budgets, observabilidade, RAG com ACL se necessário e aprovação de Segurança, Privacidade, Crédito e Jurídico.

**8. A voz do X é igual em todo celular?**  
Não é possível garantir timbre idêntico: o sintetizador e as vozes pt-BR são fornecidos pelo sistema operacional/navegador. O produto segmenta respostas, serializa a fila, aplica parâmetros expressivos e permite interromper/repetir. Validar em aparelhos-alvo antes de declarar compatibilidade universal.

**9. Como o agente aprende com rejeições?**  
No MVP, o feedback é registrado no fluxo demonstrativo. Produção requer política de retenção, rotulagem, avaliação offline e governança antes de alterar políticas/modelos.

**10. Qual é a maior lacuna para produção?**  
Dados autorizados e governados, integração real com CRM/ERP e canais, autenticação/tenancy, validação de custos e desempenho, teste mobile em dispositivos reais e aprovação do modelo operacional.

**11. O simulador indica a melhor instituição?**  
Não. Ofertas e taxas são fictícias; o ranking considera taxa mensal nominal e fórmula Price. CET, IOF, tarifas, seguros, garantias, carência e condições contratuais não estão incluídos.

**12. O índice de risco é score de crédito?**  
Não. É índice operacional demonstrativo de atraso, exposição e concentração. Não equivale ao Serasa Score ou Rating Experian e não é PD ou perda esperada.

**13. O produto explica a razão real de uma negativa?**  
Não. Apresenta hipóteses educativas; o motivo real e os dados usados devem ser solicitados à instituição credora.

**14. O que ocorre quando a API BCB falha?**  
A tela explica a indisponibilidade e oferece atalho para Integrações. Nunca inventa taxa.

**15. De onde vêm os indicadores da Tela Inicial?**  
São derivados da amostra sintética já utilizada em Financeiro, Cobrança e Recebíveis, Riscos e Planos. Status de backend/BCB são consultados nos endpoints existentes.

**16. O usuário pode personalizar?**  
Sim. Pode mostrar/ocultar e reordenar oito painéis. A preferência fica no navegador e não é enviada ao backend.

**17. A recomendação executa a ação?**  
Não. O painel orienta e navega para a área de detalhe. Aprovação continua no fluxo HITL; ações externas seguem bloqueadas.
