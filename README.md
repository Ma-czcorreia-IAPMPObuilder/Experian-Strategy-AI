# Experian Strategy AI — simulador local revisado

Agente X (pronúncia “Éks”) para triagem de recebíveis, simulação matemática de cenários e preparação de ações com aprovação humana.

## Rodar
- Python 3.9+, sem dependências externas.
- Windows: `INICIAR_WINDOWS.bat`
- macOS/Linux: `chmod +x INICIAR_MAC_LINUX.sh && ./INICIAR_MAC_LINUX.sh`
- Navegue para http://127.0.0.1:8000

## Modos do agente
- Sem `OPENAI_API_KEY`: quatro funções reais e determinísticas executadas no servidor local.
- Com `OPENAI_API_KEY` definida no ambiente do servidor: Chat Completions com tool calling, modelo opcional em `OPENAI_MODEL` (padrão `gpt-4o-mini`), limite de quatro ciclos e allowlist de ferramentas.
- A chave nunca deve ser colocada no HTML/JavaScript. Configure apenas no terminal/ambiente do servidor.
- Endpoint `GET /api/health` informa se LLM está configurado; `POST /api/agent` executa a jornada.

## API pública
`GET /api/selic` consulta SGS 432 do Banco Central como contexto macroeconômico. Não é usada para estimar score ou probabilidade individual de pagamento.

## Avatar X
Cinco estados visuais: ouvindo, analisando, orquestrando, recomendando e seguro. A voz usa Web Speech API do navegador quando suportada; não é full-duplex.

## Limites
Dados sintéticos. Nenhuma mensagem, pagamento ou alteração externa é executada. HITL registra somente uma decisão local. Deploy público, Git remoto, teste E2E e validação com PMEs ainda pendentes.

## Habilitar LLM (opcional)
A chave é configurada somente no ambiente do servidor, nunca em `index.html`.
- Windows PowerShell: `$env:OPENAI_API_KEY="sua-chave"; $env:OPENAI_MODEL="gpt-4o-mini"; py -3 server.py`
- macOS/Linux: `export OPENAI_API_KEY="sua-chave"; export OPENAI_MODEL="gpt-4o-mini"; python3 server.py`
Sem chave, a aplicação continua no modo determinístico local. Confirme `/api/health` antes da demo. Não compartilhe a chave nem a inclua no ZIP/Git.

## Deploy Vercel
Defina `simulador_local` como Root Directory. As funções serverless Python estão em `api/agent.py`, `api/selic.py` e `api/health.py`; `vercel.json` define headers básicos. Configure `OPENAI_API_KEY` como variável de ambiente server-side apenas se desejar ativar LLM tool calling. Faça redeploy após atualizar o Git. Teste os endpoints `/api/health`, `/api/selic` e `/api/agent`.

## Avatar X atualizado
O chat usa `assets/avatar_x/Avatar_X_2D_Principal.png` via wrappers SVG compatíveis; o painel de voz utiliza `Avatar_X_3D_Principal.png`. Os arquivos masters também estão em `../imagens/avatar_x/`.
