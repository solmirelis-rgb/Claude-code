"""Motor de /post: convierte los borradores guardados del tablero en videos verticales con la letra que le gusta a Sol.

Uso, desde «Claude editor»:
  .herramientas/venv/bin/python -I .trabajo.nosync/post/post.py <lista.json> [texto del nombre]

La lista es un JSON de posts. Campos, los mismos del tablero más los del archivo:
  n        carpeta de salida en Terminados/Posts («Post 15 - Tema»)
  archivo  nombre dentro de «fotos y videos/»
  s, d, v  solo clips: segundo de inicio, duración final y velocidad (0.5 = cámara lenta, si el clip es de 60 fps)
  intro    línea chica; frase: líneas separadas por \\n; la última es la del giro
  y, tam   altura (0-1920) y tamaño (100 = el del Post 4)
  base, giro  colores #rrggbb de la letra y de la última línea
  caption
Cada post queda además en «Terminados/Para el celular/<n>.mp4», en un formato liviano que abre el iPhone.
Sin sonido: la música se pone en Instagram. Revisión en .trabajo.nosync/post/ver/hoja.jpg"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

P = Path(__file__).resolve().parent
B = P.parents[1]
FF = str(B / ".herramientas/bin/ffmpeg")
M, SAL, VER = B / "fotos y videos", B / "Terminados/Posts", P / "ver"
VER.mkdir(exist_ok=True)
CEL = B / "Terminados/Para el celular"
CEL.mkdir(exist_ok=True)
ANCHO = 840       # de 1080: no toca los bordes ni los botones de Instagram
ARRIBA, ABAJO = 220, 1500
COLOR = "scale=out_color_matrix=bt709:out_range=tv"


def letra(t):
    for i in range(12):
        f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Charter.ttc", t, index=i)
        if f.getname()[1] in ("Roman", "Regular"):
            return f
    raise SystemExit("sin Charter")


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def linea(im, y, s, alto, color):
    """Dibuja al triple, junta letras, estrecha al 80 % y centra. Devuelve el ancho."""
    f, g = letra(int(alto * 3)), Image.new("L", (9000, int(alto * 5)), 0)
    d, x = ImageDraw.Draw(g), 60
    for i, c in enumerate(s):
        if c == " ":
            x += alto * 3 * .19
            continue
        d.text((x, 0), c, font=f, fill=255, stroke_width=1)
        par = s[i:i + 2]
        x += (d.textlength(par, font=f) - d.textlength(par[1:], font=f) if len(par) == 2 and par[1] != " " else d.textlength(c, font=f)) - alto * 3 * .022
    bb = g.getbbox()
    w = int((bb[2] - bb[0]) / 3 * .8)
    g = g.crop((bb[0], 0, bb[2], g.height)).resize((w, g.height // 3), Image.LANCZOS)
    im.paste(Image.new("RGBA", g.size, color + (255,)), ((1080 - w) // 2, int(y)), g)
    return w


def capas(p, y, e):
    """Una capa por línea de la frase (la chica entra con la primera)."""
    ls, res, anchos = p["frase"].split("\n"), [], []
    for k, t in enumerate(ls):
        im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        if k == 0 and p["intro"]:
            anchos.append(linea(im, y, p["intro"], 68 * e, rgb(p["base"])))
        ult = k == len(ls) - 1 and k > 0
        anchos.append(linea(im, y + (76 + k * 97) * e, t, 110 * e, rgb(p["giro"] if ult else p["base"])))
        res.append(im)
    return res, max(anchos)


def con_sombra(im):
    al, so = im.getchannel("A"), Image.new("RGBA", im.size, (0, 0, 0, 0))
    for r, op in ((30, 1.6), (12, 1.3), (4, .7)):
        c = Image.new("RGBA", im.size, (0, 0, 0, 255))
        c.putalpha(al.filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(215, int(v * op))))
        so = Image.alpha_composite(so, c)
    return Image.alpha_composite(so, im)


def ff(*a):
    subprocess.run([FF, "-v", "error", "-y", *map(str, a)], check=True)


posts = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
filtro, tiras = sys.argv[2] if len(sys.argv) > 2 else "", []
for p in posts:
    if filtro not in p["n"]:
        continue
    p = {"base": "#ffffff", "giro": "#ffd65c", "tam": 100, "y": 1100, "intro": "", "caption": "", **p}
    e, y, arch = p["tam"] / 100, p["y"], M / p["archivo"]
    cs, an = capas(p, y, e)
    while an > ANCHO:
        e -= .02
        cs, an = capas(p, y, e)
    fin = max(c.getbbox()[3] for c in cs)
    y2 = max(ARRIBA, y - max(0, fin - ABAJO))
    if y2 != y:
        cs, an = capas(p, y2, e)
    pngs = [P / f"tmp_{k}.png" for k in range(len(cs))]
    for c, f in zip(cs, pngs):
        con_sombra(c).save(f)
    clip = arch.suffix.lower() in (".mov", ".mp4", ".m4v")
    d, tmp, foto = p.get("d", 6), P / "tmp.mp4", P / "tmp_foto.png"
    if clip:
        v = p.get("v", 1)
        ent = ["-ss", p.get("s", 0), "-t", d * v, "-i", arch]
        g = f"[0:v:0]setpts=(PTS-STARTPTS)/{v},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30[b0]"
    else:
        # al doble de tamaño para que el acercamiento no tiemble
        ImageOps.fit(ImageOps.exif_transpose(Image.open(arch)).convert("RGB"), (2160, 3840), Image.LANCZOS).save(foto)
        n, ent = int(d * 30), ["-i", foto]
        g = f"[0:v]zoompan=z='1+0.06*on/{n}':x='iw/2-iw/zoom/2':y='(ih-ih/zoom)*0.42':d={n}:s=1080x1920:fps=30,{COLOR},format=yuv444p,setsar=1[b0]"
    for k, f in enumerate(pngs):
        ent += ["-loop", "1", "-framerate", "30", "-t", d, "-i", f]
        entra = f",fade=in:st={.7 * k:.2f}:d=0.35:alpha=1" if k else ""
        g += f";[{k + 1}]{COLOR},format=yuva444p{entra}[t{k}];[b{k}][t{k}]overlay=format=yuv444[b{k + 1}]"
    ff(*ent, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", g + f";[b{len(pngs)}]format=yuv420p[v]",
       "-map", "[v]", "-map", f"{len(pngs) + 1}:a", "-t", d, "-r", "30", "-c:v", "libx264", "-preset", "slow", "-crf", "14",
       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
       "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", tmp)
    sal = SAL / p["n"]
    sal.mkdir(parents=True, exist_ok=True)
    tmp.replace(sal / "video.mp4")
    # copia para el iPhone: H.264 nivel 4.1, liviana y con nombre propio
    cel, tmp_cel = CEL / f"{p['n']}.mp4", P / "tmp_cel.mp4"
    ff("-i", sal / "video.mp4", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-maxrate", "12M", "-bufsize", "24M",
       "-profile:v", "high", "-level", "4.1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
       "-color_trc", "bt709", "-tag:v", "avc1", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", tmp_cel)
    ff("-xerror", "-i", tmp_cel, "-f", "null", "-")
    tmp_cel.replace(cel)
    (sal / "caption.txt").write_text(p["caption"].strip() + "\n", encoding="utf-8")
    fila = Image.new("RGB", (270 * 3, 480))
    for i, t in enumerate((.1, d / 2, d - .15)):
        ff("-ss", t, "-i", sal / "video.mp4", "-frames:v", "1", "-vf", "scale=270:480", P / "tmp_ver.png")
        fila.paste(Image.open(P / "tmp_ver.png").convert("RGB"), (270 * i, 0))
    tiras.append(fila)
    print("ok", p["n"], "| tamaño", round(e * 100), "| ancho", an, "| y", y2, "| celular", round(cel.stat().st_size / 1e6, 1), "MB", flush=True)
if tiras:
    h = Image.new("RGB", (270 * 6, 480 * ((len(tiras) + 1) // 2)))
    for i, t in enumerate(tiras):
        h.paste(t, (810 * (i % 2), 480 * (i // 2)))
    h.save(VER / "hoja.jpg", quality=88)
for f in P.glob("tmp*"):
    f.unlink()
