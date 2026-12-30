# Registro de agentes

Fonte do PR #5 em b1c62c5, diretório apps/dark-academy/src/agents. Cada módulo abaixo tem como ID seu nome de arquivo sem extensão. Consultar contratos de entrada e saída no módulo antes de executar.

| Módulo | Missão e responsabilidade |
|---|---|
| aquisicao/capturador-ig.ts | capturador ig |
| aquisicao/closer-academy.ts | closer academy |
| aquisicao/onboarding-membro.ts | onboarding membro |
| aquisicao/sdr.ts | sdr |
| aquisicao/triagem-multimodal.ts | triagem multimodal |
| conteudo/agendador-lote.ts | agendador lote |
| conteudo/copywriter-blessed4k20.ts | copywriter blessed4k20 |
| conteudo/diretor-tokens.ts | diretor tokens |
| conteudo/minerador-hooks.ts | minerador hooks |
| conteudo/montador-criativos.ts | montador criativos |
| engenharia/assistente-producao.ts | assistente producao |
| engenharia/dev-senior.ts | dev senior |
| engenharia/qa-simulador.ts | qa simulador |
| ops/analista-funil.ts | analista funil |
| ops/secretario-0700.ts | secretario 0700 |

## Contrato desta auditoria

Para cada linha, estado PRESENTE no PR, execução pendente. Contexto limitado a fixtures da Academy. Nenhuma skill, integração, gasto ou ação externa liberada. Ferramenta candidata runner.ts. Entrada inputSchema, saída outputSchema. Exigir sucesso em tests/funnel.test.ts e contracts.ts respeitado. Registrar resultados sem dados pessoais em sessions. Logs reais indisponíveis. SDR comercial continua em simulação.

## Papéis para validação

Secretário Executivo pode coincidir com secretario-0700. QA Supervisor pode aproveitar qa-simulador. Context Keeper, Code Auditor, Cost Guardian, Growth Hunter, Creative Director, Knowledge Builder e Security Guardian são papéis a verificar, sem ativação comprovada. ERIN identifica o painel, anteriormente Jarvis.

## Modelo para extensão

Copiar para registro de tipo agente com os campos de [[records/erin]], novo ID e estado PROPOSTO. Preencher missão, responsabilidades, contexto permitido, skills autorizadas, ferramentas, autonomia, entradas, saídas, sucesso, custo, logs, testes e estado operacional. Conferir sobreposição com registry.ts antes de implementar.
