"""Vídeo âncora (tráfego pago) — kit/ancora. Uso:
  python3 kit/ancora/ancora.py plano.json palavras.json|--fake saida.mp4 [--audio locucao.mp3] [--stills t1,t2,...]
  (--fake + --audio: tempos estimados pelo texto e ajustados à duração do MP3)

plano.json  = {"cenas":[{"tipo":"texto"|"numero"|"meta"|"painel"|"final", "fala":"texto da locução da cena", ...campos visuais}]}
palavras.json = lista de {"text","start","end"} (campo "words" do ElevenLabs). Com --fake, os tempos são estimados.
A ordem das falas das cenas forma o texto da locução; cada cena começa na 1ª palavra da sua fala.
"""
import json, pathlib, re, subprocess, sys
from playwright.sync_api import sync_playwright

KIT = pathlib.Path(__file__).resolve().parent
W, H, FPS = 1080, 1920, 30


def norm(s):
    return re.sub(r"[^0-9a-zà-ú]", "", s.lower())


def palavras_falsas(plano):
    out, t = [], 0.3
    for c in plano["cenas"]:
        for w in c["fala"].split():
            d = 0.12 + 0.055 * len(w)
            out.append({"text": w, "start": round(t, 2), "end": round(t + d, 2)})
            t += d + (0.35 if w[-1] in ".?!:" else 0.08)
    return out


def montar(plano, words):
    words = [w for w in words if w.get("type", "word") == "word"]
    i, inicios = 0, []
    for c in plano["cenas"]:
        alvo = norm(c["fala"].split()[0])
        while i < len(words) and norm(words[i]["text"]) != alvo:
            i += 1
        if i >= len(words):
            raise SystemExit("não achei o início da fala: " + c["fala"][:40])
        inicios.append(i)
        i += len(c["fala"].split()) - 1
    fim_audio = words[-1]["end"]
    total = fim_audio + 1.6
    tempos = [max(0.0, words[k]["start"] - 0.15) for k in inicios]
    tempos[0] = 0.0
    rot = {"cenas": [], "painel": {"t0": 9999, "dur": 0}, "final": {"t0": 9999}, "total": round(total, 2), "legendas": []}
    for n, c in enumerate(plano["cenas"]):
        t0 = tempos[n]
        t1 = tempos[n + 1] if n + 1 < len(tempos) else total
        if c["tipo"] == "painel":
            rot["painel"] = {"t0": t0, "dur": t1 - t0}
            for k in ("titulo", "cards"):  # opcional: outra parte do painel (sempre "Imagem ilustrativa")
                if k in c:
                    rot["painel"][k] = c[k]
        elif c["tipo"] == "final":
            rot["final"] = {"t0": t0}
        else:
            v = {k: c[k] for k in c if k not in ("fala",)}
            v.update(t0=t0, dur=t1 - t0)
            rot["cenas"].append(v)
    # legendas: blocos curtos que terminam na pontuação
    bloco, quebras = [], set(inicios)
    for k, w in enumerate(words):
        if k in quebras and bloco:  # legenda nunca atravessa a troca de cena (cortes de 15/30 s ficam limpos)
            rot["legendas"].append({"t0": bloco[0]["start"] - 0.05, "t1": bloco[-1]["end"] + 0.12, "txt": " ".join(x["text"] for x in bloco)})
            bloco = []
        bloco.append(w)
        txt = " ".join(x["text"] for x in bloco)
        if w["text"][-1] in ".?!:," and len(txt) > 14 or len(txt) > 30:
            rot["legendas"].append({"t0": bloco[0]["start"] - 0.05, "t1": w["end"] + 0.12, "txt": txt})
            bloco = []
    if bloco:
        rot["legendas"].append({"t0": bloco[0]["start"] - 0.05, "t1": bloco[-1]["end"] + 0.3, "txt": " ".join(x["text"] for x in bloco)})
    for a, b in zip(rot["legendas"], rot["legendas"][1:]):
        a["t1"] = min(a["t1"] + 0.25, b["t0"])
    return rot


def main():
    a = sys.argv
    plano = json.load(open(a[1], encoding="utf-8"))
    saida = a[3]
    audio = a[a.index("--audio") + 1] if "--audio" in a else None
    if a[2] == "--fake":
        words = palavras_falsas(plano)
        if audio:  # sem tempos por palavra: estima e ajusta à duração real da locução
            dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", audio]).decode())
            k = (dur - 0.3) / (words[-1]["end"] - 0.3)
            for w in words:
                w["start"] = round(0.3 + (w["start"] - 0.3) * k, 3); w["end"] = round(0.3 + (w["end"] - 0.3) * k, 3)
    else:
        words = json.load(open(a[2], encoding="utf-8"))
    rot = montar(plano, words)
    json.dump(rot, open(saida[:-4] + ".roteiro.json", "w"), ensure_ascii=False, indent=1)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.add_init_script("window.ROTEIRO = " + json.dumps(rot, ensure_ascii=False) + ";")
        pg.goto((KIT / "ancora.html").as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        if "--stills" in a:
            pasta = pathlib.Path(saida[:-4] + "_stills"); pasta.mkdir(exist_ok=True)
            for t in [float(x) for x in a[a.index("--stills") + 1].split(",")]:
                pg.evaluate(f"setT({t})")
                pg.screenshot(path=str(pasta / f"t{t:05.2f}.jpg"), type="jpeg", quality=88)
            b.close(); print("stills", pasta); return
        ini = float(a[a.index("--de") + 1]) if "--de" in a else 0.0
        fim = float(a[a.index("--ate") + 1]) if "--ate" in a else rot["total"]
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "2", saida], stdin=subprocess.PIPE)
        n0, n1 = int(round(ini * FPS)), int(round(fim * FPS))
        for n in range(n0, n1):
            pg.evaluate(f"setT({n / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
        ff.stdin.close(); ff.wait(); b.close()
        if audio:  # junta a locução (começa em 0 s) ao vídeo
            mudo = saida[:-4] + ".mudo.mp4"; pathlib.Path(saida).rename(mudo)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mudo, "-i", audio, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                            "-af", "apad", "-shortest", "-movflags", "+faststart", saida], check=True)
            pathlib.Path(mudo).unlink()
        print("quadros", n1 - n0, "→", saida)


if __name__ == "__main__":
    main()
