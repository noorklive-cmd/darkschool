import wave, json, math, pathlib
from piper import PiperVoice
from piper.config import SynthesisConfig

voice = PiperVoice.load("out/voice.onnx")
films = {
    "Degrau": [
        "Você prometeu correr cinco quilômetros.",
        "Mas nem saiu de casa.",
        "Amanhã, mude a meta.",
        "Calce o tênis.",
        "Vá até a esquina.",
        "Lá, decida se continua.",
        "A disciplina começa antes do primeiro passo.",
    ],
    "Oferta": [
        "Seu cliente não quer uma planilha.",
        "Ele quer saber uma coisa.",
        "Posso contratar mais alguém?",
        "Antes de criar outro produto,",
        "escute a pergunta que ele repete.",
        "Depois, mostre como você resolve.",
        "Essa é a sua oferta.",
    ],
}
data = json.loads(pathlib.Path("src/timing.json").read_text())
pathlib.Path("public/series").mkdir(parents=True, exist_ok=True)
for name, lines in films.items():
    rate = voice.config.sample_rate
    sound = bytearray(int(rate * 0.28) * 2)
    cues = []
    for line in lines:
        start = math.floor(len(sound) * 12 / rate)
        for chunk in voice.synthesize(
            line, syn_config=SynthesisConfig(length_scale=1.05)
        ):
            sound.extend(chunk.audio_int16_bytes)
        cues.append(dict(line=line, start=start, end=math.ceil(len(sound) * 12 / rate)))
        sound.extend(bytes(int(rate * 0.25) * 2))
    data[name] = dict(cues=cues, duration=cues[-1]["end"] + 51)
    with wave.open("public/series/" + name + ".wav", "wb") as w:
        w.setparams((1, 2, rate, 0, "NONE", "NONE"))
        w.writeframes(sound)
print(data)
pathlib.Path("src/timing.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=2)
)
