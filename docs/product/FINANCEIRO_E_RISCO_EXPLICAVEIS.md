# Orientação Financeira e Risco Explicáveis — Experian Strategy AI

## Objetivo
Ajudar a PME a entender liquidez, recebíveis, concentração, contexto operacional e consequências de decisões. O simulador é educativo, com premissas fictícias; não substitui contador, consultor financeiro, instituição credora ou política formal de crédito.

## Fonte canônica dos dados
A carteira única está em data/demo_portfolio.json (versão 2026.12.15.1). Contém 24 PMEs sintéticas com setor, porte, persona, região, contexto, comportamento de pagamento, perfil fictício e um recebível. Não contém CNPJ/CPF, e-mail, telefone ou endereço. Não consulta bases privadas Serasa Experian, SPC, Equifax ou Quod.

Totais da amostra:
- 18 títulos vencidos: R$ 291.900.
- 6 títulos a vencer: R$ 60.500.
- Total da carteira modelada: R$ 352.400.
- Dois registros com contestação explicitamente sinalizada.

A soma é reconciliável a partir das linhas do JSON. O caixa agregado não pertence a cada comprador: é uma premissa sintética separada da PME agregada de referência:
- Caixa inicial: R$ 82.000.
- Obrigações de curto prazo: R$ 98.000.
- Saídas operacionais estimadas em 30 dias: R$ 145.000.

## Financeiro: saúde e fluxo de caixa
financeSnapshot() deriva vencidos e vincendos do mesmo portfolio consumido nas demais áreas.
- Cobertura imediata = caixa inicial / obrigações de curto prazo.
- Percentual vencido = recebíveis vencidos / carteira total.
- Saldo de cenário = caixa inicial + recebíveis a vencer × taxa hipotética de liquidação + vencidos × taxa hipotética de recuperação − saídas operacionais × fator de custo.
- Cenários conservador, base e favorável são hipóteses determinísticas para comparar sensibilidade; não são probabilidades nem previsões.
- Incremento de +5 p.p. sobre o vencido equivale matematicamente a R$ 14.595; não é recuperação observada.

## Clientes, segmento e concentração
A exposição por cliente/segmento é derivada dos 24 títulos. Participação individual é calculada somente sobre o saldo vencido quando o título está vencido. Títulos a vencer são apresentados como preventivos, sem contabilização em aging ou exposição vencida. Concentração orienta monitoramento e contingência, não restrição automática.

## Comparação de crédito
A prestação usa Price: PMT = PV × i / (1 − (1+i)^−n), em que PV é o principal, i a taxa nominal mensal e n o número de parcelas. Ofertas demonstrativas são fictícias. A comparação não inclui CET, IOF, tarifas, seguros, garantias, carência, indexação ou condições contratuais. Não constitui oferta de crédito.

## Possíveis motivos de negativa
O usuário pode explorar hipóteses educativas (caixa irregular, endividamento, atraso, concentração, documentação ou receita/histórico insuficiente). A tela oferece medidas e documentos para organizar. Não conhece a razão real, não consulta bureau e não garante aprovação; a confirmação deve ser solicitada ao credor.

## Análises de risco por cliente
A heurística operacional explicável usa:
- Atraso: dias × 1,4, limitado a 40.
- Exposição: valor em aberto / R$ 2.000, limitado a 20.
- Concentração: participação do cliente no vencido × 30, limitado a 30.
- Contestação: sinal adicional de até 10 pontos.

O resultado não é Serasa Score, Rating Experian, score SPC/Equifax/Quod, probabilidade de default (PD), perda esperada ou decisão de crédito. Não deve ser usado isoladamente para negar crédito, limitar compras, negativar, interromper fornecimento ou definir preço. A versão atual expõe contexto, fatores e mitigação qualitativa para revisão humana.

## Contexto setorial e persona
A base contém exemplos de ciclo de safra, medição de obra, repasse de convênio, glosa, aceite técnico, sazonalidade de varejo, liquidação bancária, recebimento por marco, concentração de embarcadores e baixo tíquete recorrente. O contexto altera a próxima ação: conciliar evidência, esperar vencimento, confirmar repasse, revisar concentração ou preparar contato consultivo.

## Benchmark competitivo e posicionamento
O benchmark em docs/benchmark/BENCHMARK_MERCADO_PME_2026-12.md cobre Serasa Experian, SPC Brasil, Equifax BoaVista, Quod, Conta Azul, Omie, Nibo e Asaas. Em 03/12/2026 a Serasa Experian anunciou um agente de IA no Serasa Recupera que recomenda cobrança amigável ou negativação com base no Score e nos dados da dívida. Por isso, “IA para recomendar cobrança” não é diferencial suficiente. A hipótese do X é uma camada operacional transversal: relaciona contexto/segmento, caixa, recebíveis, contestação, risco e planos com HITL. Não há teste prático dos concorrentes nem prova de superioridade ou ROI.

## BCB/SGS e contingência
BCB/SGS 432 é contexto macroeconômico, não dado de perfil do cliente. Em falha de rede, HTTP não-2xx ou payload indisponível, a UI informa indisponibilidade e não inventa taxa. Estado de integração não altera o dataset.

## Voz do X
A grafia é X; a pronúncia é “Équis”. A síntese nativa usa pt-BR preferencialmente, rate 0,94 e pitch 0,92. O timbre depende do motor e das vozes instaladas; validar nos dispositivos homologados.

## Gaps para uso real
Integrar extratos/ERP com autorização, separar realizado de previsto, reconciliar pagamentos, incorporar CET completo, credenciar conectores, criar tenancy/RBAC/auditoria, validar e monitorar modelos de risco, oferecer contestação e realizar avaliação de impacto e privacidade. Os 24 perfis são adequados para demonstração, não treinamento ou validação estatística de um modelo de risco.
