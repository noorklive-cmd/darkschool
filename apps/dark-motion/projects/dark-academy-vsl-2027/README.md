# Dark Academy · A primeira porta

Prévia de aprovação baseada no motor V1 em 29fde3e. Composição procedural em Python e FFmpeg, com a síntese local de scripts/voice.py e adaptações dos scripts de legendas e validação para 900 quadros. Não requer o Studio. Os projetos anteriores permanecem intactos.

## Reprodução

Use Python 3 com Pillow, NumPy e SciPy, Node, Bash e FFmpeg com libx264 e AAC. Na pasta deste projeto execute:

```sh
mkdir -p renders
# Use o WAV entregue em renders/ ou gere outro com Piper
bash render.sh
```

Para sintetizar, siga a instalação de Piper e o download de Faber pt_BR medium do README do motor, salvando os dois arquivos como /tmp/voice.onnx e /tmp/voice.onnx.json. Execute python voice.py antes do render. Verifique os termos do modelo antes de distribuir a voz comercialmente. O WAV é uma guia sintética. Para substituir, use renders/dark-academy-narracao.wav mono de 30 segundos e ajuste timing.json em quadros de 30 fps. O último bloco é exibido pelo CTA. Efeitos sintetizados em fx.py, sem música. Barlow Condensed e Inter incluídas com licenças OFL.

## Pendente de aprovação

V3 — Renda extra. Gravuras originais em assets/cidade.png, com quatro painéis. A porta é o motivo visual da prospecção local. A referência de linguagem foi o par de parábolas O Portão e O Farol do motor. A composição atual está em composition.py, V2 em minimal.py e V1 em original.py. Consulte c1d6d46 para o áudio e o timing da V2. A locução V3 tem 19 blocos e a cor muda a cada corte. A imagem do mapa é ilustrativa. A cena de 12 a 20 segundos é conceitual. Forneça assets/leadex.mp4 autorizado, sem dados pessoais, com oito segundos úteis em enquadramento próximo de 1:1. Mostrar cidade e segmento, filtros, mapa e acesso ao WhatsApp conforme o SRT. O render lê os primeiros 240 quadros a 30 fps sem o áudio do material. Revisar legibilidade e sincronia após a troca. Não publicar a prévia como demonstração real.

Player.jsx serve para integração futura em React. Hospedar MP4 web, pôster e VTT na pasta base. O espaço fica reservado pela proporção. Testar em Safari e Chrome móvel antes de substituir os dois players. Nenhuma alteração no site.
