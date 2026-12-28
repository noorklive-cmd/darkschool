# Dark Academy · O lado oculto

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

A V2 usa olho, triângulo, funil e tipografia cinética em preto e branco, RGB entre 12 e 20 s e CTA verde #54ff94. O telefone usa projeção em perspectiva. O arquivo original.py preserva a composição anterior. O MP4 de referência orientou o ritmo e os cortes, sem incorporação de mídia. A foto inspirou o olhar do símbolo. A página da Leadex confirmou a grafia e o filtro. A cena de 12 a 20 segundos é conceitual. Forneça assets/leadex.mp4 autorizado, sem dados pessoais, com oito segundos úteis em enquadramento próximo de 1:1. Mostrar cidade e segmento, filtros, mapa e acesso ao WhatsApp conforme o SRT. O render lê os primeiros 240 quadros a 30 fps sem o áudio do material. Revisar legibilidade e sincronia após a troca. Não publicar a prévia como demonstração real.

Player.jsx serve para integração futura em React. Hospedar MP4 web, pôster e VTT na pasta base. O espaço fica reservado pela proporção. Testar em Safari e Chrome móvel antes de substituir os dois players. Nenhuma alteração no site.
