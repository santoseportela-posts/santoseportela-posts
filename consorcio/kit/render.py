"""Renderizador de posts da Santos & Portela Consórcio (1080x1350, JPEG).

Uso: python3 consorcio/kit/render.py <post.html> <saida.jpg>

Usa o mesmo visual do kit principal (../../kit/base.css + arcos.js), sempre FUNDO CLARO, e aplica o PNG OFICIAL
da logo do consórcio (recortado pelo alfa, sem distorcer, recolorir ou redesenhar), centralizado no rodapé.
Enquanto não houver a versão oficial clara (branca/dourada) da logo, o consórcio só usa fundo claro.
"""
import sys, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image

KIT = pathlib.Path(__file__).resolve().parent
W, H = 1080, 1350
LOGO_W, LOGO_TOP = 300, 1160


def render(html_path, out_path):
    html_path = pathlib.Path(html_path).resolve()
    base_png = pathlib.Path(out_path).with_suffix(".base.png")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto(html_path.as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(base_png), clip={"x": 0, "y": 0, "width": W, "height": H})
        b.close()
    arte = Image.open(base_png).convert("RGBA")
    logo = Image.open(KIT / "logo_consorcio_fundo_claro.png").convert("RGBA")
    logo = logo.crop(logo.getbbox())
    h = round(logo.height * LOGO_W / logo.width)
    logo = logo.resize((LOGO_W, h), Image.LANCZOS)
    arte.alpha_composite(logo, ((W - LOGO_W) // 2, LOGO_TOP))
    arte.convert("RGB").save(out_path, "JPEG", quality=90, optimize=True)
    base_png.unlink()
    print("ok", out_path)


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
