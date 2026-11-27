#!/usr/bin/env python3
"""
Generador vectorial directo (PIL + Noto Sans) de las 6 capturas del frontend
de EcoSort AI (1080x2160, proporción 1:2) alineadas con los Pasos 1 al 6 de
EcoSort_AI_Global_Appathon_2027.pptx, más lámina panorámica 1920x1080 y copia PPTX.
"""

import io
import pathlib
import textwrap
import zipfile
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path("/home/emi/Documentos/EcoSort-AI")
OUT_DIR = ROOT / "docs" / "capturas_frontend"
LOGO_PATH = ROOT / "assets" / "logo_512.png"
PPT_SRC = ROOT / "EcoSort_AI_Global_Appathon_2027.pptx"
PPT_DST = ROOT / "EcoSort_AI_Global_Appathon_2027_Con_Capturas.pptx"

FONT_REG = "/usr/share/fonts/google-noto/NotoSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/google-noto/NotoSans-Bold.ttf"

W, H = 1080, 2160

# Paleta oficial Screen1.scm + NTP 900.058:2019
C_BG = "#F4F7F5"
C_DARK_GREEN = "#124116"
C_PRIMARY = "#1B5E20"
C_GREEN = "#2E7D32"
C_BLUE = "#1565C0"
C_PURPLE = "#6A1B9A"
C_TEAL = "#00695C"
C_SLATE = "#37474F"
C_RED = "#C62828"
C_BLACK = "#212121"
C_WHITE = "#FFFFFF"
C_TEXT = "#111827"
C_MUTED = "#4B5563"
C_MINT = "#A5D6A7"
C_BORDER = "#E5E7EB"


def f_reg(size: int):
    return ImageFont.truetype(FONT_REG, size)


def f_bold(size: int):
    return ImageFont.truetype(FONT_BOLD, size)


def wrap_lines(draw: ImageDraw.ImageDraw, text: str, font, max_w: int) -> list[str]:
    lines = []
    for para in text.split("\n"):
        words = para.split(" ")
        cur = ""
        for w in words:
            cand = f"{cur} {w}".strip() if cur else w
            if draw.textlength(cand, font=font) <= max_w:
                cur = cand
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, font, fill, max_w, line_gap=10) -> int:
    lines = wrap_lines(draw, text, font, max_w)
    bbox = font.getbbox("Ag")
    lh = (bbox[3] - bbox[1]) + line_gap
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def draw_button(draw, box, bg, label, font_sz=32):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle([x1, y1 + 4, x2, y2 + 4], radius=24, fill="#CBD5E1")
    draw.rounded_rectangle(box, radius=24, fill=bg)
    f = f_bold(font_sz)
    tw = draw.textlength(label, font=f)
    bbox = f.getbbox(label)
    th = bbox[3] - bbox[1]
    draw.text(((x1 + x2 - tw) / 2, (y1 + y2 - th) / 2 - 4), label, font=f, fill=C_WHITE)


def draw_shell(pts_text: str, campus_on: bool = False) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), C_BG)
    draw = ImageDraw.Draw(img)

    # Status bar
    draw.rectangle([0, 0, W, 60], fill=C_DARK_GREEN)
    draw.text((36, 16), "12:45", font=f_bold(24), fill="#E8F5E9")
    draw.text((890, 16), "5G  94%", font=f_bold(24), fill="#E8F5E9")

    # ActionBar
    draw.rectangle([0, 60, W, 168], fill=C_PRIMARY)
    draw.text((36, 94), "EcoSort AI  •  NTP 900.058", font=f_bold(36), fill=C_WHITE)

    # haHeader
    draw.rectangle([0, 168, W, 286], fill=C_PRIMARY)
    draw.line([(0, 168), (W, 168)], fill="#2E7D32", width=2)
    draw.text((36, 206), "EcoSort AI", font=f_bold(38), fill=C_WHITE)

    # Switch Campus 7C
    sw_x, sw_y = 490, 206
    sw_bg = "#66BB6A" if campus_on else "#388E3C"
    draw.rounded_rectangle([sw_x, sw_y, sw_x + 84, sw_y + 44], radius=22, fill=sw_bg)
    thumb_x = sw_x + 44 if campus_on else sw_x + 4
    draw.ellipse([thumb_x, sw_y + 4, thumb_x + 36, sw_y + 40], fill=C_WHITE)
    draw.text((sw_x + 98, sw_y + 6), "Campus 7C", font=f_reg(26), fill=C_WHITE)

    # lblEcoPuntos
    pw = draw.textlength(pts_text, font=f_bold(30))
    draw.text((W - 36 - pw, 208), pts_text, font=f_bold(30), fill=C_MINT)

    return img, draw


def draw_pet_bottle_preview(img: Image.Image, draw: ImageDraw.ImageDraw, box):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=32, fill="#0F172A", outline=C_GREEN, width=5)

    # Mesa / fondo oscuro
    draw.ellipse([x1 + 220, y2 - 120, x2 - 220, y2 - 60], fill="#020617")

    # Botella PET vertical limpia con tapa PEAD #2
    cx = (x1 + x2) // 2
    cy = (y1 + y2) // 2 + 10
    # Tapa PEAD azul
    draw.rounded_rectangle([cx - 38, cy - 235, cx + 38, cy - 190], radius=8, fill="#1D4ED8", outline="#93C5FD", width=3)
    # Cuello
    draw.polygon([(cx - 30, cy - 190), (cx + 30, cy - 190), (cx + 84, cy - 105), (cx - 84, cy - 105)], fill="#BAE6FD", outline="#E0F2FE")
    # Cuerpo PET
    draw.rounded_rectangle([cx - 88, cy - 105, cx + 88, cy + 205], radius=26, fill="#7DD3FC", outline="#E0F2FE", width=4)
    # Reflejo plástico
    draw.rounded_rectangle([cx - 64, cy - 85, cx - 44, cy + 185], radius=10, fill="#E0F2FE")
    # Etiqueta verde con código RIC
    draw.rectangle([cx - 88, cy - 10, cx + 88, cy + 115], fill="#15803D")
    lbl1 = "#1 PET"
    lbl2 = "Tapa: #2 PEAD"
    draw.text((cx - draw.textlength(lbl1, font=f_bold(30)) / 2, cy + 10), lbl1, font=f_bold(30), fill=C_WHITE)
    draw.text((cx - draw.textlength(lbl2, font=f_reg(22)) / 2, cy + 56), lbl2, font=f_reg(22), fill="#DCFCE7")

    # Esquinas visor de cámara
    m = 36
    L = 56
    for sx, sy, dx, dy in [
        (x1 + m, y1 + m, 1, 1),
        (x2 - m, y1 + m, -1, 1),
        (x1 + m, y2 - m, 1, -1),
        (x2 - m, y2 - m, -1, -1),
    ]:
        draw.line([(sx, sy), (sx + dx * L, sy)], fill="#4ADE80", width=7)
        draw.line([(sx, sy), (sx, sy + dy * L)], fill="#4ADE80", width=7)

    # Badge técnico arriba izquierda
    draw.rounded_rectangle([x1 + 32, y1 + 26, x1 + 455, y1 + 78], radius=12, fill="#020617")
    draw.text((x1 + 48, y1 + 36), "IMG_800px  •  84 KB JPEG", font=f_bold(24), fill="#86EFAC")


def make_paso1(logo: Image.Image) -> Image.Image:
    img, draw = draw_shell("0 pts")
    sub = "Visión • Clasificación NTP 900.058:2019 • Razonamiento IA"
    draw.text(((W - draw.textlength(sub, font=f_bold(26))) / 2, 326), sub, font=f_bold(26), fill=C_MUTED)

    # Preview box con logo oficial
    box = (36, 396, W - 36, 1080)
    draw.rounded_rectangle(box, radius=32, fill=C_WHITE, outline="#CBD5E1", width=4)
    logo_r = logo.resize((270, 270), Image.Resampling.LANCZOS)
    img.paste(logo_r, ((W - 270) // 2, 468))

    t1 = "Listo para escanear residuo"
    draw.text(((W - draw.textlength(t1, font=f_bold(34))) / 2, 780), t1, font=f_bold(34), fill=C_PRIMARY)
    t2 = "Modo activo: Municipal (4 colores NTP 900.058:2019).\nActiva Campus 7C arriba para segregación en 7 colores."
    y_t = 845
    for ln in t2.split("\n"):
        draw.text(((W - draw.textlength(ln, font=f_reg(26))) / 2, y_t), ln, font=f_reg(26), fill=C_MUTED)
        y_t += 40

    draw_button(draw, (36, 1120, 526, 1246), C_GREEN, "Escanear Residuo", 32)
    draw_button(draw, (554, 1120, W - 36, 1246), C_BLUE, "Subir de Galería", 32)
    draw_button(draw, (36, 1278, W - 36, 1396), C_PURPLE, "Probar Demo NTP (4 Casos Reales)", 30)
    draw_button(draw, (36, 1428, W - 36, 1546), C_SLATE, "Mi Impacto e Historial (TinyDB)", 30)

    # Chip normativo
    draw.rounded_rectangle([36, 1590, W - 36, 1765], radius=22, fill="#E8F5E9", outline=C_MINT, width=3)
    draw_wrapped(
        draw, 64, 1622,
        "Normativa activa: NTP 900.058:2019 (INACAL Perú) + D.S. 009-2019-MINAM (RAEE).\nArquitectura Ponytail: 100% guiada por eventos (0 Clock polling).",
        f_reg(26), C_PRIMARY, W - 128, line_gap=12,
    )
    return img


def make_paso2() -> Image.Image:
    img, draw = draw_shell("0 pts")
    sub = "Paso 2  •  Captura visual de empaque compuesto"
    draw.text(((W - draw.textlength(sub, font=f_bold(28))) / 2, 326), sub, font=f_bold(28), fill=C_MUTED)

    draw_pet_bottle_preview(img, draw, (36, 396, W - 36, 1080))

    draw_button(draw, (36, 1120, 526, 1246), C_GREEN, "Escanear Residuo", 32)
    draw_button(draw, (554, 1120, W - 36, 1246), C_BLUE, "Subir de Galería", 32)
    draw_button(draw, (36, 1278, W - 36, 1396), C_PURPLE, "Probar Demo NTP (4 Casos Reales)", 30)
    draw_button(draw, (36, 1428, W - 36, 1546), C_SLATE, "Mi Impacto e Historial (TinyDB)", 30)

    draw.rounded_rectangle([36, 1590, W - 36, 1790], radius=22, fill="#E8F5E9", outline=C_MINT, width=3)
    draw_wrapped(
        draw, 64, 1622,
        "Pre-procesamiento Android (ImageBase64 v2):\nRedimensionado a max 800 px JPEG (84 KB) antes de enviar por HTTPS, evitando OutOfMemoryError y reduciendo latencia a < 2.5 s.",
        f_reg(25), C_PRIMARY, W - 128, line_gap=12,
    )
    return img


def make_paso3() -> Image.Image:
    base = make_paso2().convert("RGBA")
    overlay = Image.new("RGBA", (W, H), (15, 23, 42, 150))
    comp = Image.alpha_composite(base, overlay).convert("RGB")
    draw = ImageDraw.Draw(comp)

    # Modal Notifier1.ShowProgressDialog
    mx1, my1, mx2, my2 = 76, 820, W - 76, 1240
    draw.rounded_rectangle([mx1, my1 + 8, mx2, my2 + 8], radius=32, fill="#0F172A")
    draw.rounded_rectangle([mx1, my1, mx2, my2], radius=32, fill=C_WHITE)

    draw.text((mx1 + 48, my1 + 44), "EcoSort AI", font=f_bold(40), fill=C_TEXT)

    # Spinner circular
    sx, sy = mx1 + 52, my1 + 150
    draw.arc([sx, sy, sx + 96, sy + 96], start=0, end=360, fill="#E2E8F0", width=10)
    draw.arc([sx, sy, sx + 96, sy + 96], start=-60, end=140, fill=C_GREEN, width=10)

    draw_wrapped(
        draw, sx + 132, sy - 6,
        "Clasificando material y normativa NTP 900.058...\n\nPOST JSON -> Cloudflare Worker -> Gemini 2.5 Flash (responseSchema)",
        f_reg(27), "#334155", (mx2 - sx - 170), line_gap=10,
    )
    return comp


def make_paso4() -> Image.Image:
    img, draw = draw_shell("15 pts")

    # Banner TACHO VERDE
    draw.rounded_rectangle([36, 320, W - 36, 510], radius=28, fill=C_GREEN)
    t1 = "TACHO VERDE  •  APROVECHABLES"
    t2 = "PLÁSTICO PET (#1) + TAPA PEAD (#2)  •  97%"
    draw.text(((W - draw.textlength(t1, font=f_bold(38))) / 2, 360), t1, font=f_bold(38), fill=C_WHITE)
    draw.text(((W - draw.textlength(t2, font=f_reg(28))) / 2, 430), t2, font=f_reg(28), fill=C_WHITE)

    # Card razonamiento
    draw.rounded_rectangle([36, 544, W - 36, 1650], radius=30, fill=C_WHITE, outline=C_BORDER, width=3)
    y = 588
    y = draw_wrapped(draw, 72, y, "Botella transparente de bebida con tapa rosca", f_bold(34), C_TEXT, W - 144, 10)
    y += 12
    draw.text((72, y), "Estado: REQUIERE ENJUAGUE Y SECADO PREVIO", font=f_bold(27), fill=C_BLUE)
    y += 62
    y = draw_wrapped(
        draw, 72, y,
        "Razonamiento IA: El cuerpo es tereftalato de polietileno (#1 PET) y la tapa es polietileno de alta densidad (#2 PEAD). Ambos polímeros son 100% reciclables si se elimina el líquido azucarado residual.",
        f_reg(28), "#1F2937", W - 144, 12,
    )
    y += 24

    # Caja pasos
    draw.rounded_rectangle([72, y, W - 72, y + 290], radius=16, fill="#F8FAFC")
    draw.rectangle([72, y, 82, y + 290], fill=C_GREEN)
    draw_wrapped(
        draw, 106, y + 24,
        "Pasos de preparación:\n1. Vacía por completo el líquido restante.\n2. Enjuaga ligeramente y escurre.\n3. Aplasta longitudinalmente con tapa y deposita en el TACHO VERDE.",
        f_reg(27), "#374151", W - 200, 12,
    )
    y += 330

    draw.text((72, y), "Impacto: +15 pts  •  62 g CO2e evitado", font=f_bold(32), fill=C_PRIMARY)

    draw_button(draw, (36, 1700, 526, 1830), C_TEAL, "Escuchar (Voz)", 32)
    draw_button(draw, (554, 1700, W - 36, 1830), C_GREEN, "Escanear Otro", 32)
    return img


def make_paso5() -> Image.Image:
    img, draw = draw_shell("50 pts")

    # Caso difícil 1: TACHO NEGRO (Pizza con grasa)
    draw.rounded_rectangle([36, 320, W - 36, 500], radius=28, fill=C_BLACK)
    t1 = "TACHO NEGRO  •  NO APROVECHABLES"
    t2 = "CARTÓN CON GRASA  •  PAP (20)  •  94%"
    draw.text(((W - draw.textlength(t1, font=f_bold(38))) / 2, 356), t1, font=f_bold(38), fill=C_WHITE)
    draw.text(((W - draw.textlength(t2, font=f_reg(28))) / 2, 424), t2, font=f_reg(28), fill=C_WHITE)

    draw.rounded_rectangle([36, 530, W - 36, 1340], radius=30, fill=C_WHITE, outline=C_BORDER, width=3)
    y = 570
    y = draw_wrapped(draw, 72, y, "Caja de pizza contaminada con aceite", f_bold(34), C_TEXT, W - 144, 10)
    y += 8
    draw.text((72, y), "! Estado: CONTAMINADO CON GRASA (No reciclable)", font=f_bold(26), fill=C_RED)
    y += 56
    y = draw_wrapped(
        draw, 72, y,
        "Razonamiento IA: Aunque es cartón corrugado, los lípidos impregnados arruinan el pulpeo industrial de celulosa y cambian su destino de VERDE a NEGRO.",
        f_reg(27), "#1F2937", W - 144, 11,
    )
    y += 20
    draw.rounded_rectangle([72, y, W - 72, y + 185], radius=16, fill="#F8FAFC")
    draw.rectangle([72, y, 82, y + 185], fill=C_BLACK)
    draw_wrapped(
        draw, 106, y + 20,
        "1. Rescata la tapa superior solo si está 100% limpia.\n2. Desecha la base grasosa en TACHO NEGRO.",
        f_reg(26), "#374151", W - 200, 12,
    )
    draw.text((72, 1265), "Impacto: +5 pts  •  5 g CO2e evitado", font=f_bold(28), fill=C_PRIMARY)

    # Caso difícil 2: PUNTO RAEE
    draw.rounded_rectangle([36, 1375, W - 36, 1650], radius=28, fill=C_PURPLE)
    draw.text((68, 1408), "PUNTO DE ACOPIO RAEE (D.S. 009-2019-MINAM)", font=f_bold(30), fill=C_WHITE)
    draw_wrapped(
        draw, 68, 1468,
        "Cargador USB deteriorado y cable (98%) -> Contiene tarjeta PCB y cobre recubierto en PVC. No va al camión municipal (+30 pts · 140 g CO2e).",
        f_reg(26), "#F3E8FF", W - 136, 10,
    )

    draw_button(draw, (36, 1700, 526, 1830), C_TEAL, "Escuchar (Voz)", 32)
    draw_button(draw, (554, 1700, W - 36, 1830), C_GREEN, "Escanear Otro", 32)
    return img


def make_paso6() -> Image.Image:
    img, draw = draw_shell("110 pts", campus_on=True)

    # Banner rango TinyDB
    draw.rounded_rectangle([36, 320, W - 36, 455], radius=24, fill="#E8F5E9", outline=C_MINT, width=3)
    s1 = "Rango: Reciclador Urbano  •  110 pts  •  382 g CO2e"
    draw.text(((W - draw.textlength(s1, font=f_bold(32))) / 2, 368), s1, font=f_bold(32), fill=C_PRIMARY)

    # ListView lvHistorial
    draw.rounded_rectangle([36, 488, W - 36, 1455], radius=28, fill=C_WHITE, outline=C_BORDER, width=3)
    items = [
        ("Botella PET #1 + Tapa PEAD", "+15 pts  •  62 g CO2e", "VERDE", C_GREEN, C_WHITE),
        ("Cargador USB y cable RAEE", "+30 pts  •  140 g CO2e", "RAEE", C_PURPLE, C_WHITE),
        ("Caja multicapa Tetrapak", "+15 pts  •  48 g CO2e", "AZUL 7C", C_BLUE, C_WHITE),
        ("Caja de pizza con grasa", "+5 pts  •  5 g CO2e", "NEGRO", C_BLACK, C_WHITE),
        ("Lata de aluminio limpia", "+25 pts  •  110 g CO2e", "AMARILLO 7C", "#F9A825", C_TEXT),
    ]
    y = 515
    for title, sub, tag, bg, fg in items:
        draw.text((70, y), title, font=f_bold(30), fill=C_TEXT)
        draw.text((70, y + 46), sub, font=f_reg(25), fill=C_MUTED)
        tw = draw.textlength(tag, font=f_bold(22))
        bx1 = W - 70 - tw - 36
        draw.rounded_rectangle([bx1, y + 14, W - 70, y + 66], radius=12, fill=bg)
        draw.text((bx1 + 18, y + 24), tag, font=f_bold(22), fill=fg)
        y += 182
        if y < 1400:
            draw.line([(60, y - 34), (W - 60, y - 34)], fill="#F1F5F9", width=3)

    draw.rounded_rectangle([36, 1490, W - 36, 1650], radius=22, fill="#E8F5E9", outline=C_MINT, width=3)
    draw_wrapped(
        draw, 64, 1522,
        "Persistencia TinyDB1 (EcoSortDB) + Accesibilidad:\nToca cualquier fila del historial para escuchar la síntesis en voz alta.",
        f_reg(25), C_PRIMARY, W - 128, 12,
    )

    draw_button(draw, (36, 1700, 526, 1830), C_GREEN, "Volver al Escáner", 32)
    draw_button(draw, (554, 1700, W - 36, 1830), C_RED, "Limpiar Historial", 32)
    return img


def make_showcase(logo: Image.Image) -> Image.Image:
    canvas = Image.new("RGB", (1920, 1080), "#0F2916")
    draw = ImageDraw.Draw(canvas)

    # Header
    logo_sm = logo.resize((88, 88), Image.Resampling.LANCZOS)
    canvas.paste(logo_sm, (72, 42))
    draw.text((184, 46), "EcoSort AI  •  Frontend MIT App Inventor", font=f_bold(42), fill=C_WHITE)
    draw.text((184, 102), "Visión Computacional  •  Normativa NTP 900.058:2019  •  Razonamiento Gemini 2.5 Flash", font=f_reg(24), fill=C_MINT)

    draw.rounded_rectangle([1470, 56, 1848, 114], radius=28, fill="#1E4627", outline="#66BB6A", width=3)
    draw.text((1504, 68), "Arquitectura Ponytail • 0 Polling", font=f_bold(20), fill="#DCFCE7")

    screens = [
        ("paso1_inicio_modo_ntp.png", "1. Escaneo y Modo Campus 7C", 130),
        ("paso4_resultado_tacho_verde_pet.png", "2. Diagnóstico y Razonamiento NTP", 770),
        ("paso6_mi_impacto_historial_tinydb.png", "3. Historial TinyDB y EcoPuntos", 1410),
    ]
    for fname, cap, x in screens:
        frame = Image.open(OUT_DIR / fname).resize((380, 760), Image.Resampling.LANCZOS)
        draw.rounded_rectangle([x - 10, 168, x + 390, 948], radius=28, fill="#1E293B", outline="#475569", width=4)
        canvas.paste(frame, (x, 178))
        cw = draw.textlength(cap, font=f_bold(24))
        draw.text((x + (380 - cw) / 2, 970), cap, font=f_bold(24), fill="#E2E8F0")

    foot = "github.com/aronemilio/EcoSort  •  NTP 900.058:2019 (INACAL) + D.S. 009-2019-MINAM (RAEE)"
    draw.text(((1920 - draw.textlength(foot, font=f_reg(20))) / 2, 1030), foot, font=f_reg(20), fill="#94A3B8")
    return canvas


def inject_into_pptx():
    mapping = {
        "ppt/media/image11.png": "paso1_inicio_modo_ntp.png",
        "ppt/media/image12.png": "paso2_captura_residuo.png",
        "ppt/media/image13.png": "paso3_envio_proxy_gemini.png",
        "ppt/media/image14.png": "paso4_resultado_tacho_verde_pet.png",
        "ppt/media/image15.png": "paso5_casos_dificiles_negro_y_raee.png",
        "ppt/media/image16.png": "paso6_mi_impacto_historial_tinydb.png",
    }
    with zipfile.ZipFile(PPT_SRC, "r") as zin, zipfile.ZipFile(PPT_DST, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename in mapping:
                im = Image.open(OUT_DIR / mapping[item.filename]).convert("RGB").resize((540, 1080), Image.Resampling.LANCZOS)
                buf = io.BytesIO()
                im.save(buf, format="PNG", optimize=True)
                zout.writestr(item.filename, buf.getvalue())
            else:
                zout.writestr(item, zin.read(item.filename))


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    logo = Image.open(LOGO_PATH).convert("RGB")
    outputs = {
        "paso1_inicio_modo_ntp.png": make_paso1(logo),
        "paso2_captura_residuo.png": make_paso2(),
        "paso3_envio_proxy_gemini.png": make_paso3(),
        "paso4_resultado_tacho_verde_pet.png": make_paso4(),
        "paso5_casos_dificiles_negro_y_raee.png": make_paso5(),
        "paso6_mi_impacto_historial_tinydb.png": make_paso6(),
    }
    for name, im in outputs.items():
        p = OUT_DIR / name
        im.save(p, format="PNG", optimize=True)
        print(f"OK {name}: {im.size} ({p.stat().st_size // 1024} KB)")

    sc = make_showcase(logo)
    sc_path = OUT_DIR / "lamina_showcase_3_pantallas_16x9.png"
    sc.save(sc_path, format="PNG", optimize=True)
    print(f"OK {sc_path.name}: {sc.size} ({sc_path.stat().st_size // 1024} KB)")

    if PPT_SRC.exists():
        inject_into_pptx()
        print(f"PPTX actualizado en copia: {PPT_DST} ({PPT_DST.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
