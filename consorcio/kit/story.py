"""Renderizador de STORIES Santos & Portela CONSÓRCIO (1080x1920, 9:16, JPEG).

Uso: python3 consorcio/kit/story.py consorcio/stories/AAAA-MM-DD_slug.html stories/AAAA-MM-DD_slug.jpg <claro|escuro>

O HTML segue o modelo dos posts (base.css + story.css + arcos.js). Os arcos, desenhados para 4:5,
são esticados por "slice" para cobrir 9:16 sem distorcer. A logo é o PNG OFICIAL recortado pelo alfa,
260 px de largura, centralizada, topo em y=1600 (fora da barra de resposta do story).
"""
import sys, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image

KIT = pathlib.Path(__file__).resolve().parent
W, H = 1080, 1920
LOGO_W, LOGO_TOP = 260, 1600


def render(html_path, out_path, fundo):
    html_path = pathlib.Path(html_path).resolve()
    base_png = pathlib.Path(out_path).with_suffix(".base.png")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto(html_path.as_uri())
        pg.evaluate("document.fonts.ready")
        pg.evaluate("""() => { const s = document.querySelector('svg.arcos');
            if (s) { s.setAttribute('height', '1920'); s.setAttribute('preserveAspectRatio', 'xMidYMid slice');
                     s.style.height = '1920px'; } }""")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(base_png), clip={"x": 0, "y": 0, "width": W, "height": H})
        b.close()
    arte = Image.open(base_png).convert("RGBA")
    nome = "logo_consorcio_fundo_claro.png" if fundo == "claro" else "logo_consorcio_fundo_escuro.png"
    logo = Image.open(KIT / nome).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    h = round(logo.height * LOGO_W / logo.width)
    logo = logo.resize((LOGO_W, h), Image.LANCZOS)
    arte.alpha_composite(logo, ((W - LOGO_W) // 2, LOGO_TOP))
    arte.convert("RGB").save(out_path, "JPEG", quality=90, optimize=True)
    base_png.unlink()
    print("ok", out_path)


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3])
