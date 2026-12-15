# Orientação Financeira e Risco Explicáveis — Experian Strategy AI

## Objetivo
Ajudar a PME a entender liquidez, recebíveis, concentração de clientes, custo potencial de dívida e sinais operacionais de risco. Simulador educativo com premissas fictícias; não substitui contador, consultor financeiro, instituição credora ou política formal de crédito.

## Financeiro: saúde e fluxo de caixa
Premissas: caixa inicial R$ 38.000; recebíveis a vencer R$ 118.100; recebíveis vencidos R$ 64.300; carteira total R$ 182.400; compromissos de 15 dias R$ 50.000; saídas operacionais mensais R$ 112.000.
- Cobertura imediata = caixa inicial / compromissos dos próximos 15 dias. Abaixo de 1,0x indica que o caixa disponível isoladamente não cobre as obrigações consideradas.
- Percentual vencido = recebíveis vencidos / carteira total.
- Saldo final de 30 dias = caixa inicial + recebíveis a vencer × percentual de liquidação assumido + recebíveis vencidos × recuperação assumida − saídas operacionais × fator de custo.
- Cenários: conservador (72% dos vincendos, 15% do vencido e 108% das saídas), base (90%, 35%, 100%) e favorável (97%, 55%, 96%). São premissas de estresse, não probabilidades nem previsões.

## Clientes e concentração
A carteira vencida contém cinco registros artificiais. Participação de cada cliente = saldo do título / total vencido. Concentração alta reduz diversificação de entradas e deve orientar monitoramento e contingência, não restrição automática.

## Comparação de crédito
A prestação usa Price: PMT = PV × i / (1 − (1+i)^−n), em que PV é principal, i é taxa nominal mensal e n é número de parcelas. Ofertas demonstrativas de 1,89%, 2,29% e 2,75% ao mês são fictícias. A ordenação compara apenas custo nominal e exclui CET, IOF, tarifas, seguros, garantias, carência, indexação e condições contratuais. Solicite propostas completas e valide capacidade de pagamento no cenário conservador.

## Possíveis motivos de negativa
O usuário escolhe hipótese (caixa irregular, endividamento, atraso, concentração, documentos ou receita/histórico insuficiente). A tela oferece medidas e documentos. Não conhece a razão real nem consulta bureau; a confirmação deve ser solicitada ao credor. Trate divergências por canais oficiais.

## Análises de risco por cliente
Índice operacional demonstrativo = min(100, atraso (dias) × 1,4 limitado a 40 + exposição (R$) / 2.000 limitado a 20 + participação no saldo vencido × 30). Faixas: alto ≥55, moderado ≥35 e baixo abaixo de 35. Não é probabilidade, score Serasa, rating, PD, LGD ou perda esperada.
A recomendação mostra mitigação e cenários qualitativos favorável/adverso. Não automatiza limite, concessão, recusa, negativação, interrupção de fornecimento ou cobrança.

## BCB/SGS e contingência
A taxa BCB/SGS 432 é contexto macroeconômico. Em falha de rede, HTTP não-2xx ou payload indisponível, a UI informa indisponibilidade, não inventa valor e oferece navegação para Integrações.

## Voz do X
A grafia é X; a pronúncia é “Équis”. A síntese nativa usa pt-BR preferencialmente, rate 0,94 e pitch 0,92. O timbre depende do motor e das vozes instaladas; validar nos dispositivos homologados.

## Gaps para uso real
Importar extratos/ERP com autorização, separar realizado de previsto, projetar 13 semanas, reconciliar pagamentos, incorporar CET integral, credenciar conectores, criar tenancy/RBAC/auditoria, validar e monitorar modelos de risco, oferecer contestação e realizar avaliação de impacto e privacidade.

## Tela Inicial e navegação por decisão
Os indicadores do cockpit derivam dos mesmos dados sintéticos usados pelas páginas de domínio. Cobertura de caixa, exposição por cliente, sinal operacional de risco, ações pendentes e recomendações aguardando revisão são determinísticos; não são calculados por LLM. Cada widget aponta para a página de detalhe. A personalização de oito módulos é local ao navegador. Status das integrações é atualizado sob demanda; falhas são expostas sem inventar valor.
