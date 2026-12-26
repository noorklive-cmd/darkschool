import json, wave
from pathlib import Path
import numpy as np
from kokoro_onnx import Kokoro

engine = Kokoro("out/kokoro-v1.0.int8.onnx", "out/voices-v1.0.bin")
stories = {
    "Portao": (
        "pm_santa",
        [
            ("Um rei colocou um guarda", 1, 0.05),
            ("na porta do castelo.", 0.96, 0.38),
            ("Toda noite, ele perguntava:", 1.04, 0.22),
            ("Quem tentou entrar?", 0.91, 0.54),
            ("Até que o guarda respondeu:", 1.03, 0.26),
            ("Majestade...", 0.86, 0.36),
            ("Quem abre o portão é o senhor.", 0.95, 0.66),
            ("E você?", 0.92, 0.24),
            ("O que deixa entrar na sua mente", 1.05, 0.06),
            ("antes de dormir?", 0.9, 0.3),
        ],
    ),
    "Farol": (
        "pf_dora",
        [
            ("O barco estava à deriva.", 0.95, 0.35),
            ("O capitão acendeu outra lanterna.", 1.05, 0.22),
            ("Depois, mais uma.", 0.91, 0.45),
            ("O convés ficou lindo.", 1, 0.36),
            ("E o barco?", 0.91, 0.42),
            ("Continuou perdido.", 0.89, 0.6),
            ("Ontem, você passou três horas", 1.04, 0.04),
            ("escolhendo a cor da sua marca.", 1.02, 0.48),
            ("Com quantos clientes conversou?", 0.92, 0.3),
        ],
    ),
}
timing = Path("src/timing.json")
data = json.loads(timing.read_text())
for title, (voice, lines) in stories.items():
    rate = 24000
    audio = bytearray(2 * rate // 3)
    cues = []
    for line, speed, pause in lines:
        samples, sr = engine.create(line, voice=voice, speed=speed, lang="pt-br")
        assert sr == rate
        start = len(audio) // 2000
        audio.extend((np.clip(samples, -1, 1) * 30000).astype("<i2").tobytes())
        cues.append(dict(line=line, start=start, end=len(audio) // 2000))
        audio.extend(bytes(round(rate * pause) * 2))
        print(line, len(samples) / rate, flush=True)
    with wave.open("public/series/" + title + ".wav", "wb") as out:
        out.setparams((1, 2, rate, 0, "NONE", "NONE"))
        out.writeframes(audio)
    data[title] = dict(cues=cues, duration=cues[-1]["end"] + 46)
timing.write_text(json.dumps(data, ensure_ascii=False, indent=2))
