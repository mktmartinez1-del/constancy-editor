#!/usr/bin/env python3
"""Exemplo do estilo 17 · Letras Vermelhas (código 28): vídeo real de 69 s, formato 01 Dica de valor (caixinha de pergunta), sem música.
Tipografia cinética vermelha e branca sobre o vídeo, sem fundo artificial. Ficha em estilos/estilos-7-16.md (seção 17).
Camadas: vídeo (com filtro) → cenas r (palavra gigante atrás da cabeça) / inserto de filme → camada "kin" com todas as palavras faladas."""
import html, json, os, re, sys
sys.path.insert(0, "%MOTOR%")   # caminho da pasta motor/
from cenas_base import tema, escrever, palavras, dur_video, recorte, cena

T = tema("28"); W = palavras(); VDUR = dur_video()
FIM = round(VDUR, 2)

FONTE = '@import url("https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800;900&family=Inter:wght@600;800&display=block");'
VERM = """background-image:
        radial-gradient(circle at 18% 30%, rgba(255,140,165,.55) 0 7%, transparent 8%),
        radial-gradient(circle at 62% 70%, rgba(255,120,150,.45) 0 9%, transparent 10%),
        radial-gradient(circle at 82% 22%, rgba(255,170,185,.40) 0 5%, transparent 6%),
        linear-gradient(180deg, #ff2433, #d8000f);
    background-size: 150px 150px, 210px 210px, 120px 120px, 100% 100%;
    -webkit-background-clip: text; background-clip: text; color: transparent;
    filter: drop-shadow(0 6px 16px rgba(0,0,0,.28));"""
BASE = FONTE + """
    #root .l1 { font-family: Montserrat, sans-serif; font-weight: 800; color: #fff; letter-spacing: -.035em; line-height: 1; text-shadow: 0 3px 16px rgba(0,0,0,.45); }
    #root .l2 { display: inline-block; font-family: Montserrat, sans-serif; font-weight: 900; letter-spacing: -.05em; line-height: .86; white-space: nowrap; padding: .2em .06em .04em; margin: -.2em -.06em -.04em; %VERM% }
    #root .l3 { font-family: Montserrat, sans-serif; font-weight: 900; color: #fff; letter-spacing: -.04em; line-height: 1; text-shadow: 0 4px 20px rgba(0,0,0,.5); }
    #root .w { display: inline-block; opacity: 0; }
    #root .row { position: absolute; left: 40px; right: 40px; text-align: center; white-space: nowrap; }
""".replace("%VERM%", VERM)

def tam(txt, alvo, maxw=980, k=0.70):
    """Tamanho da palavra gigante para caber em maxw px (Montserrat Black ≈ 0,70 em por letra)."""
    return int(min(alvo, maxw / max(1, len(txt)) / k))

def ws(t0, n):
    """n palavras faladas a partir da que começa em t0."""
    i = min(range(len(W)), key=lambda k: abs(W[k]["start"] - t0))
    return [(W[k]["text"], W[k]["start"]) for k in range(i, i + n)]

# ---------------- blocos empilhados (linha 1 branca · linha 2 gigante vermelha · linha 3 branca) ----------------
# atras=True: a linha 2 está na cena r (atrás da cabeça); aqui ficam só as linhas 1 e 3.
B = [
    dict(t0=4.43, t1=5.96, l1=ws(3.92, 4), l2=("constantemente.", 5.01), y=262, lado=-1),
    dict(t0=5.96, t1=7.34, l1=ws(5.96, 3), l2=("NÃO.", 6.75), atras=True, y=255, l3=None),
    dict(t0=7.34, t1=9.96, l1=ws(7.34, 3), l2=("acessível", 8.06), l3=ws(8.72, 4), y=262, lado=1),
    dict(t0=11.85, t1=13.15, l1=ws(11.85, 3), l2=("US$ 300 mil", 12.28), y=262, lado=-1),
    dict(t0=15.48, t1=17.88, l1=ws(15.63, 4), l2=("1,5 MILHÃO", 16.43), l3=ws(17.01, 2), y=262, lado=1),
    dict(t0=17.88, t1=20.06, l1=ws(17.88, 3), l2=("25%", 18.46), atras=True, l3=ws(19.19, 2), y=255),
    dict(t0=21.66, t1=23.05, l1=ws(21.66, 1), l2=("imóvel", 21.81), l3=[("nos", 22.39), ("EUA", 22.54)], y=262, lado=-1),
    dict(t0=28.06, t1=30.90, l1=ws(28.06, 4), l2=("25%", 29.52), atras=True, l3=ws(30.03, 2), y=255),
    dict(t0=30.90, t1=35.77, l1=ws(30.90, 3), l2=("R$ 370–380 mil", 31.34), l3=ws(33.95, 4), y=262, lado=1),
    dict(t0=35.77, t1=38.03, l1=ws(35.77, 6), l2=("fazer", 37.01), l3=ws(37.30, 2), y=262, lado=-1),
    dict(t0=39.84, t1=41.74, l1=ws(39.84, 3), l2=("DONO", 40.43), l3=ws(40.79, 2), y=262, lado=1),
    dict(t0=45.01, t1=46.32, l1=ws(45.01, 3), l2=("aluguel.", 45.45), y=262, lado=-1),
    dict(t0=47.84, t1=49.30, l1=ws(47.84, 4), l2=("financiamento.", 48.65), y=262, lado=1),
    dict(t0=49.30, t1=51.55, l1=ws(49.30, 2), l2=("DOLARIZOU", 49.88), atras=True, l3=ws(50.54, 2), y=255),
    dict(t0=53.95, t1=55.47, l1=ws(53.95, 4), l2=("parcela.", 54.74), y=262, lado=-1),
    dict(t0=55.47, t1=57.58, l1=ws(55.76, 4), l2=("VANTAGEM", 56.49), y=262, lado=1),
    dict(t0=60.42, t1=62.31, l1=ws(60.42, 6), l2=("real", 61.87), y=262, lado=-1),
    dict(t0=63.11, t1=64.86, l1=ws(63.11, 3), l2=("sólido,", 63.55), l3=ws(64.06, 3), y=262, lado=1),
    dict(t0=64.86, t1=66.16, l1=ws(64.86, 3), l2=("IMÓVEL", 65.73), atras=True, y=255),
    dict(t0=66.16, t1=FIM + .3, l1=ws(66.16, 5), l2=("IMÓVEL", 65.73), atras=True, l3=ws(67.11, 4), y=255),
]
# trechos sem palavra na tela: a caixinha (0–3,4) e o inserto do filme (Pix de 1 milhão)
INSERTO = (25.16, 28.03)
SEM = [(0.0, 3.40), INSERTO]

def bloco_html(i, b):
    l1 = " ".join(f'<span id="k{i}-a{n}" class="w">{html.escape(w)}</span>' for n, (w, _) in enumerate(b["l1"]))
    l3 = " ".join(f'<span id="k{i}-c{n}" class="w">{html.escape(w)}</span>' for n, (w, _) in enumerate(b.get("l3") or []))
    y = b["y"]
    if b.get("atras"):   # linha 1 no topo, linha 3 no peito/colo (a 2 está na cena r)
        partes = [f'<div class="row l1" style="top:{y + 40}px;font-size:66px">{l1}</div>']
        if l3: partes.append(f'<div class="row l3" style="top:1330px;font-size:{tam(" ".join(w for w, _ in b["l3"]), 112, 940, 0.62)}px">{l3}</div>')
    else:
        txt, _ = b["l2"]
        s2 = tam(txt, 200)
        partes = [f'<div class="row l1" style="top:{y}px;font-size:64px">{l1}</div>',
                  f'<div class="row" style="top:{y + 48}px"><span id="k{i}-b" class="l2" style="font-size:{s2}px">{html.escape(txt)}</span></div>']
        if l3: partes.append(f'<div class="row l3" style="top:{y + 48 + int(s2 * .78)}px;font-size:{tam(" ".join(w for w, _ in b["l3"]), 96, 900, 0.62)}px;text-align:{"right" if b.get("lado", 1) > 0 else "left"};padding:0 70px">{l3}</div>')
    return f'<div id="k{i}" style="position:absolute;inset:0">' + "".join(partes) + "</div>"

def bloco_js(i, b):
    js = []
    for n, (_, t) in enumerate(b["l1"]):
        js.append(f'tl.fromTo("#k{i}-a{n}", {{opacity:0, x:-26, filter:"blur(8px)"}}, {{opacity:1, x:0, filter:"blur(0px)", duration:.16, ease:"power3.out"}}, {t:.2f});')
    if not b.get("atras"):
        _, t = b["l2"]; lado = b.get("lado", 1)
        js.append(f'tl.fromTo("#k{i}-b", {{opacity:0, x:{-320 * lado}, scaleX:1.35, filter:"blur(26px)"}}, {{opacity:1, x:0, scaleX:1, filter:"blur(0px)", duration:.3, ease:"expo.out"}}, {t:.2f});')
        js.append(f'tl.fromTo("#k{i}-b", {{scale:1}}, {{scale:1.04, duration:{max(.3, b["t1"] - t - .2):.2f}, ease:"none", immediateRender:false}}, {t + .3:.2f});')
    for n, (_, t) in enumerate(b.get("l3") or []):
        js.append(f'tl.fromTo("#k{i}-c{n}", {{opacity:0, scale:1.5}}, {{opacity:1, scale:1, duration:.16, ease:"back.out(2.4)"}}, {t:.2f});')
    js.append(f'tl.to("#k{i}", {{opacity:0, filter:"blur(14px)", scale:.94, duration:.14, ease:"power3.in"}}, {b["t1"] - .14:.2f});')
    return "\n    ".join(js)

def coberto(t):
    return any(b["t0"] - .02 <= t < b["t1"] - .02 for b in B) or any(a <= t < z for a, z in SEM)

# palavras soltas: uma (ou duas curtinhas) por vez, branca, no colo (sobre a calça escura)
SOLTAS = []
for w in W:
    if coberto(w["start"]): continue
    ult = SOLTAS[-1] if SOLTAS else None
    if (ult and len(ult["text"].split()) == 1 and w["start"] - ult["end"] < .25 and not ult["text"].endswith((".", ",", "?"))
            and (len(ult["text"]) <= 3 or w["start"] - ult["start"] < .3) and len(ult["text"]) + len(w["text"]) <= 13):
        ult["text"] += " " + w["text"]; ult["end"] = w["end"]; continue
    SOLTAS.append(dict(text=w["text"], start=w["start"], end=w["end"]))
def solta_html(n, w):
    return f'<div id="s{n}" class="row l3" style="top:1360px;font-size:94px;opacity:0">{html.escape(w["text"])}</div>'
def solta_js(n, w, prox):
    fim = min(prox, w["start"] + 1.0) if prox else w["start"] + .8
    fim = max(fim, w["start"] + .22)
    return (f'tl.fromTo("#s{n}", {{opacity:0, scale:1.28}}, {{opacity:1, scale:1, duration:.1, ease:"power3.out"}}, {w["start"]:.2f}); '
            f'tl.set("#s{n}", {{opacity:0}}, {fim:.2f});')

starts = sorted([w["start"] for w in SOLTAS] + [b["t0"] for b in B] + [a for a, _ in SEM[1:]])
def proximo(t):
    return next((s for s in starts if s > t + .01), None)

kin_body = "\n".join(bloco_html(i, b) for i, b in enumerate(B)) + "\n" + "\n".join(solta_html(n, w) for n, w in enumerate(SOLTAS))
kin_js = "\n    ".join(bloco_js(i, b) for i, b in enumerate(B)) + "\n    " + "\n    ".join(solta_js(n, w, proximo(w["start"])) for n, w in enumerate(SOLTAS)) + f"\n    tl.set({{}}, {{}}, {FIM});"

# ---------------- cenas no vídeo (trilha 1) ----------------
CENAS = {"c01": (0.0, 3.42, "f")}
S = {}

# c01 · a caixinha de pergunta (mesma da v1/v2)
PERG = [("Precisa", 0.06), ("ser", 0.57), ("milionário", 0.72), ("para", 1.23), ("comprar", 1.37), ("uma", 1.66),
        ("casa", 1.81), ("nos", 2.03), ("Estados", 2.25), ("Unidos?", 2.54)]
pal = " ".join(f'<i id="c01-w{n}" class="{"mil" if w == "milionário" else ""}">{w}</i>' for n, (w, _) in enumerate(PERG))
S["c01"] = dict(css=FONTE + """
    #c01-q { position: absolute; left: 120px; right: 120px; top: 262px; background: #fff; border-radius: 40px; padding: 70px 46px 40px; text-align: center; box-shadow: 0 30px 80px rgba(0,0,0,.45); transform-origin: 50% 0%; }
    #c01-av { position: absolute; left: 50%; top: -52px; margin-left: -52px; width: 104px; height: 104px; border-radius: 50%; padding: 6px; background: conic-gradient(from 200deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
    #c01-av div { width: 100%; height: 100%; border-radius: 50%; background: #dfe3e8; border: 5px solid #fff; position: relative; overflow: hidden; }
    #c01-av div::before { content: ""; position: absolute; left: 30px; top: 16px; width: 32px; height: 32px; border-radius: 50%; background: #a9b1bb; }
    #c01-av div::after { content: ""; position: absolute; left: 14px; top: 54px; width: 64px; height: 50px; border-radius: 32px 32px 0 0; background: #a9b1bb; }
    #c01-h { font-family: Inter, sans-serif; font-weight: 600; font-size: 30px; color: #8e8e8e; margin-bottom: 14px; }
    #c01-t { font-family: Montserrat, sans-serif; font-weight: 800; font-size: 54px; line-height: 1.12; letter-spacing: -.035em; color: #111; }
    #c01-t i { font-style: normal; opacity: .22; display: inline-block; }
    #c01-t i.mil { color: #e3121b; }
""", body=f'<div id="c01-q"><div id="c01-av"><div></div></div><div id="c01-h">Pergunta de um seguidor</div><div id="c01-t">{pal}</div></div>',
js="""tl.fromTo("#c01-q", { scale: .82, rotation: -3 }, { scale: 1, rotation: 0, duration: .45, ease: "back.out(2)" }, 0);
""" + "".join(f'    tl.to("#c01-w{n}", {{ opacity: 1, duration: .1 }}, {max(0.0, t - 0.02):.2f});\n' for n, (_, t) in enumerate(PERG)) + """
    tl.to("#c01-q", { x: -900, filter: "blur(20px)", duration: .3, ease: "power3.in" }, 3.1);
""")

# cenas r: vídeo nítido do próprio trecho → palavra gigante → a pessoa recortada por cima
def atras(sid, a, b, txt, t, recorte_id=None, top=318, alvo=300):
    CENAS[sid] = (a, b, "r")
    d = round(b - a, 3); s = tam(txt, alvo, 1020)
    S[sid] = dict(css=BASE, body=f"""
    <video id="{sid}-bg" class="clip" data-start="0" data-duration="{d}" src="assets/video/bg_{sid}.mp4" muted playsinline style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video>
    <div class="row" style="top:{top}px;left:0;right:0"><span id="{sid}-g" class="l2" style="font-size:{s}px">{html.escape(txt)}</span></div>
    {recorte(recorte_id or sid, d)}
""", js=f"""
    tl.fromTo("#{sid}-g", {{opacity:0, x:-340, scaleX:1.35, filter:"blur(26px)"}}, {{opacity:1, x:0, scaleX:1, filter:"blur(0px)", duration:.3, ease:"expo.out"}}, {t - a:.2f});
    tl.fromTo("#{sid}-g", {{scale:1}}, {{scale:1.05, duration:{max(.3, b - t - .3):.2f}, ease:"none", immediateRender:false}}, {t - a + .3:.2f});
""")

atras("c03", 5.94, 7.34, "NÃO.", 6.75, top=360, alvo=330)
atras("c05r", 17.88, 20.04, "25%", 18.46, top=360, alvo=330)
atras("c08", 28.05, 30.9, "25%", 29.52, top=360, alvo=330)
atras("c13", 49.29, 51.5, "DOLARIZOU", 49.88, top=390)
atras("c17", 64.86, FIM, "IMÓVEL", 65.73, top=380)

# inserto: comprovante num quadro de filme + carimbo "NÃO PRECISA"
a, b = INSERTO
CENAS["ins"] = (a, b, "m")
furos = "".join(f'<i style="left:{x}px"></i>' for x in range(20, 1080, 74))
S["ins"] = dict(css=BASE + """
    #ins-f { position: absolute; inset: 0; background: #120607; }
    #ins-f .fx { position: absolute; left: 0; right: 0; height: 150px; background: #1d0b0c; }
    #ins-f .fx i { position: absolute; top: 48px; width: 40px; height: 54px; border-radius: 8px; background: #f3e9e1; opacity: .92; }
    #ins-f .fx b { position: absolute; left: 0; right: 0; top: 112px; text-align: center; font: 800 26px Montserrat, sans-serif; color: #e3a23a; letter-spacing: .2em; }
    #ins-p { position: absolute; left: 70px; right: 70px; top: 190px; bottom: 190px; background: #fbf8f3; border-radius: 6px; padding: 90px 70px; box-shadow: 0 0 0 2px rgba(0,0,0,.2); font-family: Inter, sans-serif; color: #222; }
    #ins-p .tt { font-weight: 800; font-size: 54px; letter-spacing: -.03em; }
    #ins-p .sb { font-weight: 600; font-size: 32px; color: #888; margin-top: 10px; }
    #ins-p .vl { font-family: Montserrat, sans-serif; font-weight: 900; font-size: 120px; letter-spacing: -.05em; margin-top: 120px; }
    #ins-p .ln { height: 26px; border-radius: 6px; background: #ddd6cd; margin-top: 34px; }
    #ins-p .dd { display: flex; justify-content: space-between; font-weight: 700; font-size: 36px; margin-top: 50px; color: #444; border-top: 3px dashed #d6cdc2; padding-top: 30px; }
    #ins-st { position: absolute; left: 190px; top: 760px; width: 700px; text-align: center; border: 22px solid #e3121b; border-radius: 26px; padding: 26px 0 34px; color: #e3121b;
        font: 900 104px/1 Montserrat, sans-serif; letter-spacing: -.04em; transform: rotate(-12deg); mix-blend-mode: multiply; opacity: .92; }
""", body=f"""
    <div id="ins-f"><div class="fx" style="top:0">{furos}<b>CONSTANCY 35</b></div><div class="fx" style="bottom:0">{furos}</div></div>
    <div id="ins-p"><div class="tt">Comprovante de transferência</div><div class="sb">Pix · agora</div>
      <div class="vl">R$ 1.000.000,00</div><div class="ln" style="width:80%"></div><div class="ln" style="width:62%"></div><div class="ln" style="width:72%"></div>
      <div style="height:330px"></div><div class="dd"><span>Destino</span><span>Estados Unidos</span></div><div class="dd"><span>Para</span><span>comprar a casa</span></div></div>
    <div id="ins-st">NÃO PRECISA</div>
""", js=f"""
    tl.fromTo("#ins-p", {{y:80, scale:1.08}}, {{y:0, scale:1, duration:.45, ease:"expo.out"}}, 0);
    tl.fromTo("#ins-f, #ins-p", {{x:0}}, {{x:-14, duration:{b - a:.2f}, ease:"none", immediateRender:false}}, 0);
    tl.fromTo("#ins-st", {{opacity:0, scale:2.4}}, {{opacity:.92, scale:1, duration:.22, ease:"power4.in"}}, {26.39 - a:.2f});
    tl.fromTo("#ins-p", {{x:0}}, {{x:10, duration:.04, yoyo:true, repeat:3, immediateRender:false}}, {26.61 - a:.2f});
""")

PUNCH = [4.43, 11.85, 15.63, 21.81, 33.95, 37.01, 40.43, 45.45, 54.74, 56.49, 63.55]
CUES = [
    {"t": 0.02, "som": "pop", "vol": 0.16},
    {"t": 3.1, "som": "whoosh-rapido", "vol": 0.14},
    *[{"t": round(b["l2"][1], 2), "som": "whoosh-rapido", "vol": 0.11} for b in B],
    {"t": 25.16, "som": "swipe", "vol": 0.14}, {"t": 26.39, "som": "impacto", "vol": 0.18},
]

# legendas padrão desligadas (as palavras estão na camada "kin")
extra = (f'<div id="kin" data-composition-id="kin" data-composition-src="compositions/kin.html" data-start="0" data-duration="{FIM}" '
         f'data-track-index="4" data-width="1080" data-height="1920"></div>')
escrever(CENAS, S, T, W, FIM, VDUR, punch=PUNCH, inicio_legendas=999, extra_root="", cam_split=(1.2, 360))
idx = open("index.html").read()
idx = idx.replace('      <div id="legendas"', "      " + extra + '\n      <div id="legendas"', 1)
open("index.html", "w").write(idx)
open("compositions/kin.html", "w").write(cena("kin", T, BASE, kin_body, kin_js))
os.makedirs("audio", exist_ok=True)
json.dump(CUES, open("audio/cues.json", "w"), indent=1)
print(f"blocos {len(B)} · palavras soltas {len(SOLTAS)}")
