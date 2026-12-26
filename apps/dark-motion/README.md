# DARK MOTION ENGINE™ — V1

Motor original de motion graphics monocromático da Dark School. Composições React/Remotion geradas quadro a quadro, sem API de IA, banco de dados, chave, assinatura adicional ou serviço de renderização remoto.

## Decisão (26/12/2026)
Módulo isolado em `apps/dark-motion/`, branch `feat/dark-motion-engine-v1`. Direção: preto, branco e grafite, tipografia editorial e formas vetoriais animadas. Todas as imagens gráficas e frases da demonstração foram criadas para este projeto; não foram extraídas do TikTok. A referência não foi usada como fonte de assets. A primeira versão é exclusivamente visual (sem trilha, narração ou postagem automática).

## Requisitos
- Node.js 22 ou 24 e npm; testado com Node 24.24.0.
- FFmpeg e ffprobe disponíveis no PATH.
- Internet na primeira instalação para npm e download do navegador do Remotion. Depois, render local sem APIs.
- Consulte a [licença do Remotion](https://www.remotion.dev/license). A instalação não concede licença comercial fora dos termos aplicáveis. Não habilite runners pagos ou serviços de terceiros.

## Executar localmente
A partir da raiz do repositório:
```sh
cd apps/dark-motion
npm ci
npx remotion browser ensure
npm run studio
```
O Studio lista as três composições. Se necessário, execute o comando de render em outro terminal:
```sh
npm run render -- discipline out/dark-motion-v1.mp4 --codec=h264 --pixel-format=yuv420p --muted --concurrency=4
npm run validate -- out/dark-motion-v1.mp4
```
Para usar outro modelo, substitua `discipline` por `strategy` ou `orbital` e dê outro nome ao arquivo de saída. Em máquinas com pouca RAM, use `--concurrency=1`. O navegador padrão do Remotion é baixado gratuitamente; não é preciso Chrome instalado.

| ID | Conteúdo |
| --- | --- |
| discipline | Tipografia cinética, relógio, quadrados, progresso, geometria e resolução. |
| strategy | Tabuleiro geométrico, estratégia e peça estilizada. |
| orbital | Esferas procedurais, elipses e órbitas. |

## Personalizar o texto
Crie um arquivo `props.json` local com o template escolhido e exatamente cinco pares de frases, mantendo cada linha curta para preservar a legibilidade. Exemplo:
```json
{"template":"discipline","lines":[["O TEMPO","NÃO ESPERA."],["FOCO","É ESCOLHA."],["CADA DIA","CONTA."],["FAÇA O","DIFÍCIL."],["VÁ EM","FRENTE."]]}
```
```sh
npm run render -- discipline out/custom.mp4 --props=props.json --codec=h264 --pixel-format=yuv420p --muted
npm run validate -- out/custom.mp4
```
Use o mesmo ID no comando e em props. A V1 não valida semântica/tamanho de textos personalizados; revise no Studio antes de renderizar.

## Validação
`scripts/validate.mjs` verifica codec, dimensões, FPS, quantidade de frames, duração e formato de pixel via ffprobe; decodifica integralmente com FFmpeg para checar erros. `validation.json` registra a primeira execução real. O vídeo foi examinado em cinco instantes representativos (1,5; 4,5; 7,5; 10,5; 13,5 s).

O executor de avaliação não disponibilizava Chromium do sistema; foi usado o navegador baixado pelo Remotion. O ambiente isolado também bloqueava a enumeração de interfaces do SO, embora permitisse loopback local; o teste usou um shim temporário de Node para informar somente a interface 127.0.0.1 quando a enumeração falhava. Essa adaptação não é necessária em computadores comuns e não é distribuída no módulo.

## Próximo teste
Os modelos strategy e orbital já renderizaram um quadro de teste (frame 45). Renderizar integralmente esses dois modelos, revisar tipografia com textos longos e, em seguida, adicionar narração autorizada e sincronização de áudio como etapa opcional. Não existe publicação automática nesta V1. Os vídeos de saída e node_modules ficam fora do Git.

Assinatura da agência: **We design what moves business forward.**
