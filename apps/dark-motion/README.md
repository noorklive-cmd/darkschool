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

## Série narrada

As composições Degrau (disciplina e psicologia) e Oferta (marketing e empreendedorismo) usam projeção ortográfica de sólidos, câmera animada e legendas por frase. As composições anteriores continuam disponíveis com os parâmetros originais.

Com Node 24, FFmpeg, ffprobe e Chromium instalado em /usr/bin/chromium, execute `npm ci` e `npm run series` nesta pasta. Os MP4 finais e as legendas SRT ficam em out/master, com vídeo H.264 vertical a 24 fps e voz AAC normalizada. O script valida os tempos das frases, os fluxos de mídia e a decodificação integral. Os WAV e os tempos estão versionados para renderização offline após a instalação.

### Regravar a voz

Edite os roteiros em scripts/voice.py. Para sintetizar localmente com [Piper Faber pt_BR medium](https://huggingface.co/rhasspy/piper-voices/tree/main/pt/pt_BR/faber/medium), em um ambiente Python 3.12 separado, execute

```bash
python -m pip install piper-tts==1.9.2
mkdir -p out
for ext in onnx onnx.json; do
  curl -fL "https://huggingface.co/rhasspy/piper-voices/resolve/main/pt/pt_BR/faber/medium/pt_BR-faber-medium.$ext" -o "out/voice.$ext"
done
python scripts/voice.py
npm run series
```

A síntese pode variar entre execuções. Confira os cortes, a largura das palavras e o movimento após mudanças no texto. A coreografia foi desenhada para sete frases em cada filme.

## Parábolas ilustradas · III e IV

Referência original indicada por Alex — [Reel de @alexdes1gner_](https://www.instagram.com/reel/DEvYJQ1xIwW/) ([link compartilhado](https://www.instagram.com/share/Eyu_emSdY)). Os quadros consultados orientaram o contraste, a continuidade do personagem e a legenda serifada central. Nenhum trecho do Reel foi incorporado. As duas gravuras foram geradas para estas histórias. O áudio do Reel não foi usado como modelo vocal.

- O Portão usa a voz pm_santa, com pausas na conversa entre o rei e o guarda.
- O Farol usa pf_dora, com uma pergunta dirigida a quem está começando um negócio.

Execute `npm run parables` após a instalação descrita acima. Os arquivos finais ficam em out/master. O comando usa as vozes gravadas no repositório e não exige baixar os modelos.

Para alterar o roteiro, edite scripts/parables.py. Cada item contém texto, velocidade e pausa em segundos. Os índices de corte em src/Parable.jsx acompanham as frases. A síntese local pode ser reproduzida em ambiente Python 3.12 com [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx).

```bash
python -m pip install kokoro-onnx==0.7.0
mkdir -p out
for file in kokoro-v1.0.int8.onnx voices-v1.0.bin; do
  curl -fL "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$file" -o "out/$file"
done
python scripts/parables.py
npm run parables
```
