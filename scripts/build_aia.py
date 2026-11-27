#!/usr/bin/env python3
"""
Generador determinista de EcoSortAI_MVP.aia para MIT App Inventor (YaVersion 233).
Construye Screen1.scm (UI monopantalla NTP 900.058:2019) y Screen1.bky (bloques reactivos, 0 Clock polling).
"""

import json
import pathlib
import xml.etree.ElementTree as ET
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_AIA = ROOT / "appinventor" / "EcoSortAI_MVP.aia"

SYSTEM_PROMPT_NTP = (
    "Eres EcoSort AI, auditor de materiales y residuos en Peru segun NTP 900.058:2019 (INACAL) "
    "y D.S. 009-2019-MINAM (RAEE). Responde SIEMPRE en 4 lineas breves y claras en espanol: "
    "1) TACHO: [VERDE | MARRON | NEGRO | ROJO | BLANCO | AZUL | AMARILLO | PLOMO | PUNTO_RAEE] "
    "2) MATERIAL: [PET #1, PEAD #2, PP #5, TETRAPAK, CARTON, VIDRIO, METAL, ORGANICO, RAEE o PELIGROSO] "
    "3) RAZONAMIENTO: explica composicion y si grasa/aceite/suciedad cambia el tacho a NEGRO. "
    "4) PASOS: 2 o 3 acciones concretas de enjuague, desensamble o disposicion."
)

# Colores ARGB hex de App Inventor (&HAARRGGBB)
C_BG       = "&HFFF4F7F5"
C_PRIMARY  = "&HFF1B5E20"
C_GREEN    = "&HFF2E7D32"
C_BLUE     = "&HFF1565C0"
C_PURPLE   = "&HFF6A1B9A"
C_TEAL     = "&HFF00695C"
C_SLATE    = "&HFF37474F"
C_RED      = "&HFFC62828"
C_WHITE    = "&HFFFFFFFF"
C_TEXT     = "&HFF111827"
C_MUTED    = "&HFF4B5563"
C_MINT     = "&HFFA5D6A7"


def build_scm() -> str:
    uuid_counter = [0]

    def uid() -> str:
        uuid_counter[0] += 1
        return str(uuid_counter[0])

    def comp(name, ctype, version, props=None, children=None):
        node = {"$Name": name, "$Type": ctype, "$Version": str(version), "Uuid": uid()}
        if props:
            node.update(props)
        if children:
            node["$Components"] = children
        return node

    scm = {
        "authURL": ["ai2.appinventor.mit.edu"],
        "YaVersion": "233",
        "Source": "Form",
        "Properties": {
            "$Name": "Screen1",
            "$Type": "Form",
            "$Version": "32",
            "ActionBar": "True",
            "AppName": "EcoSortAI",
            "BackgroundColor": C_BG,
            "Icon": "logo_512.png",
            "ScreenOrientation": "portrait",
            "Scrollable": "False",
            "Sizing": "Responsive",
            "Theme": "AppTheme.Light.DarkActionBar",
            "Title": "EcoSort AI · NTP 900.058",
            "Uuid": "0",
            "$Components": [
                # HEADER FIJO
                comp("haHeader", "HorizontalArrangement", 4, {
                    "AlignVertical": "2",
                    "BackgroundColor": C_PRIMARY,
                    "Height": "56",
                    "Width": "-2",
                }, [
                    comp("lblTitulo", "Label", 6, {
                        "FontBold": "True",
                        "FontSize": "18",
                        "Text": "  ♻️ EcoSort AI",
                        "TextColor": C_WHITE,
                        "Width": "-2",
                    }),
                    comp("swModoCampus", "Switch", 2, {
                        "FontSize": "12",
                        "On": "False",
                        "Text": "Campus 7C",
                        "TextColor": C_WHITE,
                    }),
                    comp("lblEcoPuntos", "Label", 6, {
                        "FontBold": "True",
                        "FontSize": "14",
                        "Text": "  🌱 0 pts  ",
                        "TextColor": C_MINT,
                    }),
                ]),

                # VISTA 1: ESCANEO (Activa al iniciar)
                comp("vaEscaneo", "VerticalArrangement", 4, {
                    "AlignHorizontal": "3",
                    "Height": "-2",
                    "Visible": "True",
                    "Width": "-2",
                }, [
                    comp("lblSubtitulo", "Label", 6, {
                        "FontBold": "True",
                        "FontSize": "13",
                        "Text": "Visión · Clasificación NTP 900.058:2019 · Razonamiento IA",
                        "TextAlignment": "1",
                        "TextColor": C_MUTED,
                        "Width": "-2",
                    }),
                    comp("imgPreview", "Image", 8, {
                        "Height": "220",
                        "ScalePictureToFit": "True",
                        "Width": "-2",
                    }),
                    comp("haBotonesFoto", "HorizontalArrangement", 4, {
                        "AlignHorizontal": "3",
                        "Width": "-2",
                    }, [
                        comp("btnCamara", "Button", 8, {
                            "BackgroundColor": C_GREEN,
                            "FontBold": "True",
                            "FontSize": "15",
                            "Height": "52",
                            "Shape": "1",
                            "Text": "📷 Escanear",
                            "TextColor": C_WHITE,
                            "Width": "-2",
                        }),
                        comp("btnGaleria", "Button", 8, {
                            "BackgroundColor": C_BLUE,
                            "FontBold": "True",
                            "FontSize": "15",
                            "Height": "52",
                            "Shape": "1",
                            "Text": "🖼️ Galería",
                            "TextColor": C_WHITE,
                            "Width": "-2",
                        }),
                    ]),
                    comp("btnProbarDemo", "Button", 8, {
                        "BackgroundColor": C_PURPLE,
                        "FontBold": "True",
                        "FontSize": "14",
                        "Height": "46",
                        "Shape": "1",
                        "Text": "⚡ Probar Demo NTP (3 Casos Reales)",
                        "TextColor": C_WHITE,
                        "Width": "-2",
                    }),
                    comp("btnVerHistorial", "Button", 8, {
                        "BackgroundColor": C_SLATE,
                        "FontBold": "True",
                        "FontSize": "14",
                        "Height": "46",
                        "Shape": "1",
                        "Text": "📊 Mi Impacto e Historial",
                        "TextColor": C_WHITE,
                        "Width": "-2",
                    }),
                ]),

                # VISTA 2: RESULTADO Y RAZONAMIENTO
                comp("vaResultado", "VerticalScrollArrangement", 2, {
                    "AlignHorizontal": "3",
                    "Height": "-2",
                    "Visible": "False",
                    "Width": "-2",
                }, [
                    comp("vaBannerTacho", "VerticalArrangement", 4, {
                        "AlignHorizontal": "3",
                        "BackgroundColor": C_GREEN,
                        "Width": "-2",
                    }, [
                        comp("lblTachoEtiqueta", "Label", 6, {
                            "FontBold": "True",
                            "FontSize": "18",
                            "Text": "TACHO VERDE · APROVECHABLES",
                            "TextAlignment": "1",
                            "TextColor": C_WHITE,
                            "Width": "-2",
                        }),
                        comp("lblMaterialBadge", "Label", 6, {
                            "FontSize": "13",
                            "Text": "Normativa NTP 900.058:2019",
                            "TextAlignment": "1",
                            "TextColor": C_WHITE,
                            "Width": "-2",
                        }),
                    ]),
                    comp("vaCardRazonamiento", "VerticalArrangement", 4, {
                        "BackgroundColor": C_WHITE,
                        "Width": "-2",
                    }, [
                        comp("lblObjetoDetectado", "Label", 6, {
                            "FontBold": "True",
                            "FontSize": "16",
                            "Text": "Residuo detectado",
                            "TextColor": C_TEXT,
                            "Width": "-2",
                        }),
                        comp("lblEstadoLimpieza", "Label", 6, {
                            "FontBold": "True",
                            "FontSize": "13",
                            "Text": "Estado: Pendiente",
                            "TextColor": C_GREEN,
                            "Width": "-2",
                        }),
                        comp("lblRazonamiento", "Label", 6, {
                            "FontSize": "14",
                            "Text": "Análisis de razonamiento IA...",
                            "TextColor": C_TEXT,
                            "Width": "-2",
                        }),
                        comp("lblPasosAccion", "Label", 6, {
                            "FontSize": "14",
                            "Text": "Pasos de disposición...",
                            "TextColor": C_MUTED,
                            "Width": "-2",
                        }),
                        comp("lblImpactoCO2", "Label", 6, {
                            "FontBold": "True",
                            "FontSize": "14",
                            "Text": "🌍 Impacto: +15 pts · 45 g CO2 evitado",
                            "TextColor": C_PRIMARY,
                            "Width": "-2",
                        }),
                    ]),
                    comp("haAccionesResultado", "HorizontalArrangement", 4, {
                        "AlignHorizontal": "3",
                        "Width": "-2",
                    }, [
                        comp("btnLeerVoz", "Button", 8, {
                            "BackgroundColor": C_TEAL,
                            "FontBold": "True",
                            "FontSize": "14",
                            "Height": "48",
                            "Shape": "1",
                            "Text": "🔊 Escuchar",
                            "TextColor": C_WHITE,
                            "Width": "-2",
                        }),
                        comp("btnNuevoEscaneo", "Button", 8, {
                            "BackgroundColor": C_GREEN,
                            "FontBold": "True",
                            "FontSize": "14",
                            "Height": "48",
                            "Shape": "1",
                            "Text": "🔄 Escanear Otro",
                            "TextColor": C_WHITE,
                            "Width": "-2",
                        }),
                    ]),
                ]),

                # VISTA 3: HISTORIAL E IMPACTO
                comp("vaHistorial", "VerticalArrangement", 4, {
                    "AlignHorizontal": "3",
                    "Height": "-2",
                    "Visible": "False",
                    "Width": "-2",
                }, [
                    comp("lblResumenTotal", "Label", 6, {
                        "FontBold": "True",
                        "FontSize": "16",
                        "Text": "🌱 0 pts · 0 g CO2 evitado",
                        "TextAlignment": "1",
                        "TextColor": C_PRIMARY,
                        "Width": "-2",
                    }),
                    comp("lvHistorial", "ListView", 12, {
                        "BackgroundColor": C_WHITE,
                        "Height": "-2",
                        "TextColor": C_TEXT,
                        "TextSize": "14",
                        "Width": "-2",
                    }),
                    comp("haAccionesHistorial", "HorizontalArrangement", 4, {
                        "AlignHorizontal": "3",
                        "Width": "-2",
                    }, [
                        comp("btnVolverInicio", "Button", 8, {
                            "BackgroundColor": C_GREEN,
                            "FontBold": "True",
                            "FontSize": "14",
                            "Height": "48",
                            "Shape": "1",
                            "Text": "⬅️ Volver",
                            "TextColor": C_WHITE,
                            "Width": "-2",
                        }),
                        comp("btnLimpiarHistorial", "Button", 8, {
                            "BackgroundColor": C_RED,
                            "FontBold": "True",
                            "FontSize": "14",
                            "Height": "48",
                            "Shape": "1",
                            "Text": "🗑️ Limpiar",
                            "TextColor": C_WHITE,
                            "Width": "-2",
                        }),
                    ]),
                ]),

                # COMPONENTES NO VISIBLES (0 Clock polling)
                comp("Camera1", "Camera", 3),
                comp("ImagePicker1", "ImagePicker", 6, {"Text": "Galería"}),
                comp("ChatBot1", "ChatBot", 6, {"System": SYSTEM_PROMPT_NTP}),
                comp("Web1", "Web", 9, {"Timeout": "15000"}),
                comp("TinyDB1", "TinyDB", 3, {"Namespace": "EcoSortDB"}),
                comp("Notifier1", "Notifier", 7),
                comp("TextToSpeech1", "TextToSpeech", 6, {"Language": "es"}),
            ],
        },
    }
    return "#|\n$JSON\n" + json.dumps(scm, ensure_ascii=False) + "\n|#"


def build_bky() -> str:
    """Genera bloques Blockly limpios, 100% guiados por eventos y sin bloques huérfanos."""
    idx = [0]

    def bid(prefix="b"):
        idx[0] += 1
        return f"{prefix}_{idx[0]}"

    def esc(text: str) -> str:
        return (
            text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
        )

    def blk_text(val: str) -> str:
        return f'<block type="text" id="{bid("txt")}"><field name="TEXT">{esc(val)}</field></block>'

    def blk_num(val: int) -> str:
        return f'<block type="math_number" id="{bid("num")}"><field name="NUM">{val}</field></block>'

    def blk_bool(val: bool) -> str:
        return f'<block type="logic_boolean" id="{bid("boo")}"><field name="BOOL">{"TRUE" if val else "FALSE"}</field></block>'

    def blk_get(var: str) -> str:
        return f'<block type="lexical_variable_get" id="{bid("get")}"><field name="VAR">{esc(var)}</field></block>'

    def blk_set_var(var: str, val_xml: str, nxt: str = "") -> str:
        nxt_xml = f"<next>{nxt}</next>" if nxt else ""
        return (
            f'<block type="lexical_variable_set" id="{bid("setv")}">'
            f'<field name="VAR">{esc(var)}</field>'
            f'<value name="VALUE">{val_xml}</value>{nxt_xml}</block>'
        )

    def blk_set_prop(ctype: str, cname: str, prop: str, val_xml: str, nxt: str = "") -> str:
        nxt_xml = f"<next>{nxt}</next>" if nxt else ""
        return (
            f'<block type="component_set_get" id="{bid("setp")}">'
            f'<mutation component_type="{ctype}" set_or_get="set" property_name="{prop}" is_generic="false" instance_name="{cname}"></mutation>'
            f'<field name="COMPONENT_SELECTOR">{cname}</field>'
            f'<field name="PROP">{prop}</field>'
            f'<value name="VALUE">{val_xml}</value>{nxt_xml}</block>'
        )

    def blk_get_prop(ctype: str, cname: str, prop: str) -> str:
        return (
            f'<block type="component_set_get" id="{bid("getp")}">'
            f'<mutation component_type="{ctype}" set_or_get="get" property_name="{prop}" is_generic="false" instance_name="{cname}"></mutation>'
            f'<field name="COMPONENT_SELECTOR">{cname}</field>'
            f'<field name="PROP">{prop}</field></block>'
        )

    def blk_method(ctype: str, cname: str, mname: str, args=None, has_return=False, nxt: str = "") -> str:
        args = args or []
        vals = "".join(f'<value name="ARG{i}">{a}</value>' for i, a in enumerate(args))
        nxt_xml = f"<next>{nxt}</next>" if (nxt and not has_return) else ""
        return (
            f'<block type="component_method" id="{bid("mth")}">'
            f'<mutation component_type="{ctype}" method_name="{mname}" is_generic="false" instance_name="{cname}"></mutation>'
            f'<field name="COMPONENT_SELECTOR">{cname}</field>{vals}{nxt_xml}</block>'
        )

    def blk_join(items: list[str]) -> str:
        vals = "".join(f'<value name="ADD{i}">{it}</value>' for i, it in enumerate(items))
        return f'<block type="text_join" id="{bid("jn")}"><mutation items="{len(items)}"></mutation>{vals}</block>'

    def blk_color(rgb_list: list[int]) -> str:
        items = "".join(f'<value name="ADD{i}">{blk_num(c)}</value>' for i, c in enumerate(rgb_list))
        lst = f'<block type="lists_create_with" id="{bid("rgb")}"><mutation items="3"></mutation>{items}</block>'
        return f'<block type="color_make_color" id="{bid("clr")}"><value name="COLORLIST">{lst}</value></block>'

    def blk_add(a: str, b: str) -> str:
        return (
            f'<block type="math_add" id="{bid("add")}"><mutation items="2"></mutation>'
            f'<value name="NUM0">{a}</value><value name="NUM1">{b}</value></block>'
        )

    def blk_cmp(op: str, a: str, b: str) -> str:
        return (
            f'<block type="math_compare" id="{bid("cmp")}"><field name="OP">{op}</field>'
            f'<value name="A">{a}</value><value name="B">{b}</value></block>'
        )

    def blk_or(a: str, b: str) -> str:
        return (
            f'<block type="logic_or" id="{bid("lor")}"><mutation items="2"></mutation>'
            f'<field name="OP">OR</field>'
            f'<value name="A">{a}</value><value name="B">{b}</value></block>'
        )

    def blk_contains_uc(text_xml: str, kw: str) -> str:
        return (
            f'<block type="text_contains" id="{bid("cnt")}">'
            f'<value name="TEXT"><block type="text_changeCase" id="{bid("upc")}"><field name="OP">UPCASE</field>'
            f'<value name="TEXT">{text_xml}</value></block></value>'
            f'<value name="PIECE">{blk_text(kw)}</value></block>'
        )

    def blk_dict_get(dict_xml: str, key: str, not_found_xml: str) -> str:
        return (
            f'<block type="dictionaries_lookup" id="{bid("dlk")}">'
            f'<value name="KEY">{blk_text(key)}</value>'
            f'<value name="DICT">{dict_xml}</value>'
            f'<value name="NOTFOUND">{not_found_xml}</value></block>'
        )

    def blk_chain(stmts: list[str]) -> str:
        """Encadena sentencias secuenciales inyectando <next> antes del cierre </block>."""
        acc = ""
        for s in reversed(stmts):
            if not acc:
                acc = s
            else:
                assert s.endswith("</block>")
                acc = s[:-8] + f"<next>{acc}</next></block>"
        return acc

    def blk_event(ctype: str, cname: str, ename: str, body: str, x: int, y: int) -> str:
        return (
            f'<block type="component_event" id="{bid("evt")}" x="{x}" y="{y}">'
            f'<mutation component_type="{ctype}" is_generic="false" instance_name="{cname}" event_name="{ename}"></mutation>'
            f'<field name="COMPONENT_SELECTOR">{cname}</field>'
            f'<statement name="DO">{body}</statement></block>'
        )

    def blk_global(name: str, val_xml: str, x: int, y: int) -> str:
        return (
            f'<block type="global_declaration" id="{bid("glb")}" x="{x}" y="{y}">'
            f'<field name="NAME">{name}</field><value name="VALUE">{val_xml}</value></block>'
        )

    def blk_call_proc(name: str, args=None) -> str:
        args = args or []
        mut = "".join(f'<arg name="{a_name}"></arg>' for a_name, _ in args)
        vals = "".join(f'<value name="ARG{i}">{a_xml}</value>' for i, (_, a_xml) in enumerate(args))
        return (
            f'<block type="procedures_callnoreturn" id="{bid("call")}">'
            f'<mutation name="{name}">{mut}</mutation>'
            f'<field name="PROCNAME">{name}</field>{vals}</block>'
        )

    def blk_def_proc(name: str, arg_names: list[str], body: str, x: int, y: int) -> str:
        mut = "".join(f'<arg name="{a}"></arg>' for a in arg_names)
        fields = "".join(f'<field name="VAR{i}">{a}</field>' for i, a in enumerate(arg_names))
        return (
            f'<block type="procedures_defnoreturn" id="{bid("proc")}" x="{x}" y="{y}">'
            f'<mutation>{mut}</mutation>{fields}'
            f'<field name="NAME">{name}</field>'
            f'<statement name="STACK">{body}</statement></block>'
        )

    # Helpers de vistas virtuales (Monopantalla Ponytail)
    def switch_view(show: str) -> str:
        return blk_chain([
            blk_set_prop("VerticalArrangement", "vaEscaneo", "Visible", blk_bool(show == "vaEscaneo")),
            blk_set_prop("VerticalScrollArrangement", "vaResultado", "Visible", blk_bool(show == "vaResultado")),
            blk_set_prop("VerticalArrangement", "vaHistorial", "Visible", blk_bool(show == "vaHistorial")),
        ])

    # Procedimiento procGuardarImpacto(etiqueta, puntos, co2) con Rangos Gamificados
    rango_expr = (
        f'<block type="controls_choose" id="{bid("rng1")}">'
        f'<value name="TEST">{blk_cmp("LT", blk_get("global gPuntos"), blk_num(50))}</value>'
        f'<value name="THENRETURN">{blk_text("🌱 Semilla Circular")}</value>'
        f'<value name="ELSERETURN">'
        f'<block type="controls_choose" id="{bid("rng2")}">'
        f'<value name="TEST">{blk_cmp("LT", blk_get("global gPuntos"), blk_num(150))}</value>'
        f'<value name="THENRETURN">{blk_text("🌿 Reciclador Urbano")}</value>'
        f'<value name="ELSERETURN">{blk_text("🌳 Guardián NTP 900.058")}</value></block>'
        f'</value></block>'
    )
    proc_guardar = blk_def_proc(
        "procGuardarImpacto",
        ["etiqueta", "puntos", "co2"],
        blk_chain([
            blk_set_var("global gPuntos", blk_add(blk_get("global gPuntos"), blk_get("puntos"))),
            blk_set_var("global gCO2", blk_add(blk_get("global gCO2"), blk_get("co2"))),
            f'<block type="lists_add_items" id="{bid("ladd")}"><mutation items="1"></mutation>'
            f'<value name="LIST">{blk_get("global gHistorial")}</value>'
            f'<value name="ITEM0">{blk_join([blk_get("etiqueta"), blk_text(" (+"), blk_get("puntos"), blk_text(" pts · "), blk_get("co2"), blk_text("g CO2)")])}</value></block>',
            blk_method("TinyDB", "TinyDB1", "StoreValue", [blk_text("total_puntos"), blk_get("global gPuntos")]),
            blk_method("TinyDB", "TinyDB1", "StoreValue", [blk_text("total_co2_g"), blk_get("global gCO2")]),
            blk_method("TinyDB", "TinyDB1", "StoreValue", [blk_text("historial_items"), blk_get("global gHistorial")]),
            blk_set_prop("Label", "lblEcoPuntos", "Text", blk_join([blk_text("  🌱 "), blk_get("global gPuntos"), blk_text(" pts  ")])),
            blk_set_prop("Label", "lblResumenTotal", "Text", blk_join([rango_expr, blk_text(" · "), blk_get("global gPuntos"), blk_text(" pts · "), blk_get("global gCO2"), blk_text(" g CO2")])),
            blk_set_prop("ListView", "lvHistorial", "Elements", blk_get("global gHistorial")),
        ]),
        x=20, y=280,
    )

    # Procedimiento procPintarBannerNTP(textoEvaluar) — 9 Destinos NTP 900.058:2019 + Contraste
    def banner_style(rgb: list[int], txt_rgb: list[int], etiqueta: str, tacho_id: str) -> str:
        return blk_chain([
            blk_set_prop("VerticalArrangement", "vaBannerTacho", "BackgroundColor", blk_color(rgb)),
            blk_set_prop("Label", "lblTachoEtiqueta", "TextColor", blk_color(txt_rgb)),
            blk_set_prop("Label", "lblMaterialBadge", "TextColor", blk_color(txt_rgb)),
            blk_set_prop("Label", "lblTachoEtiqueta", "Text", blk_text(etiqueta)),
            blk_set_var("global gTachoActual", blk_text(tacho_id)),
        ])

    def has_kw(kw: str) -> str:
        return blk_contains_uc(blk_get("textoEvaluar"), kw)

    proc_pintar_banner = blk_def_proc(
        "procPintarBannerNTP",
        ["textoEvaluar"],
        (
            f'<block type="controls_if" id="{bid("pbn")}"><mutation elseif="7" else="1"></mutation>'
            f'<value name="IF0">{has_kw("ROJO")}</value>'
            f'<statement name="DO0">{banner_style([198, 40, 40], [255, 255, 255], "TACHO ROJO · PELIGROSOS", "ROJO")}</statement>'
            f'<value name="IF1">{has_kw("RAEE")}</value>'
            f'<statement name="DO1">{banner_style([106, 27, 154], [255, 255, 255], "PUNTO DE ACOPIO RAEE OFICIAL", "RAEE")}</statement>'
            f'<value name="IF2">{has_kw("NEGRO")}</value>'
            f'<statement name="DO2">{banner_style([33, 33, 33], [255, 255, 255], "TACHO NEGRO · NO APROVECHABLES", "NEGRO")}</statement>'
            f'<value name="IF3">{has_kw("MARR")}</value>'
            f'<statement name="DO3">{banner_style([109, 76, 65], [255, 255, 255], "TACHO MARRÓN · ORGÁNICOS", "MARRÓN")}</statement>'
            f'<value name="IF4">{has_kw("BLANCO")}</value>'
            f'<statement name="DO4">{banner_style([245, 245, 245], [17, 24, 39], "TACHO BLANCO · PLÁSTICOS (CAMPUS 7C)", "BLANCO")}</statement>'
            f'<value name="IF5">{has_kw("AZUL")}</value>'
            f'<statement name="DO5">{banner_style([21, 101, 192], [255, 255, 255], "TACHO AZUL · PAPEL Y CARTÓN (CAMPUS 7C)", "AZUL")}</statement>'
            f'<value name="IF6">{has_kw("AMARILLO")}</value>'
            f'<statement name="DO6">{banner_style([249, 168, 37], [17, 24, 39], "TACHO AMARILLO · METALES (CAMPUS 7C)", "AMARILLO")}</statement>'
            f'<value name="IF7">{has_kw("PLOMO")}</value>'
            f'<statement name="DO7">{banner_style([97, 97, 97], [255, 255, 255], "TACHO PLOMO · VIDRIO (CAMPUS 7C)", "PLOMO")}</statement>'
            f'<statement name="ELSE">{banner_style([46, 125, 50], [255, 255, 255], "TACHO VERDE · APROVECHABLES (MUNICIPAL)", "VERDE")}</statement></block>'
        ),
        x=1120, y=280,
    )

    # Procedimiento procClasificarMaterialYEstado(textoEvaluar) — Taxonomía Materiales + Contaminación + CO2
    def set_mat(badge: str, mat_id: str, pts: int, co2: int) -> str:
        return blk_chain([
            blk_set_prop("Label", "lblMaterialBadge", "Text", blk_text(badge)),
            blk_set_var("global gMaterialActual", blk_text(mat_id)),
            blk_set_var("global gPuntosActuales", blk_num(pts)),
            blk_set_var("global gCO2Actual", blk_num(co2)),
        ])

    mat_if = (
        f'<block type="controls_if" id="{bid("mat")}"><mutation elseif="8" else="1"></mutation>'
        f'<value name="IF0">{blk_or(has_kw("RAEE"), has_kw("ELECTR"))}</value>'
        f'<statement name="DO0">{set_mat("RAEE · D.S. 009-2019-MINAM", "RAEE", 30, 140)}</statement>'
        f'<value name="IF1">{has_kw("TETRA")}</value>'
        f'<statement name="DO1">{set_mat("MULTICAPA TETRAPAK · C/PAP (84)", "TETRAPAK", 15, 48)}</statement>'
        f'<value name="IF2">{blk_or(has_kw("PEAD"), has_kw("HDPE"))}</value>'
        f'<statement name="DO2">{set_mat("PLÁSTICO PEAD (#2) · Alta Densidad", "PEAD #2", 15, 55)}</statement>'
        f'<value name="IF3">{has_kw("PET")}</value>'
        f'<statement name="DO3">{set_mat("PLÁSTICO PET (#1) · Tereftalato", "PET #1", 15, 62)}</statement>'
        f'<value name="IF4">{blk_or(has_kw("PP"), has_kw("POLIPROP"))}</value>'
        f'<statement name="DO4">{set_mat("PLÁSTICO PP (#5) · Polipropileno", "PP #5", 15, 45)}</statement>'
        f'<value name="IF5">{has_kw("VIDRIO")}</value>'
        f'<statement name="DO5">{set_mat("VIDRIO RECICLABLE · GL (70)", "VIDRIO", 20, 85)}</statement>'
        f'<value name="IF6">{blk_or(has_kw("METAL"), has_kw("LATA"))}</value>'
        f'<statement name="DO6">{set_mat("METAL / ALUMINIO · ALU (41)", "METAL", 25, 110)}</statement>'
        f'<value name="IF7">{blk_or(has_kw("CART"), has_kw("PAPEL"))}</value>'
        f'<statement name="DO7">{set_mat("PAPEL Y CARTÓN · PAP (20)", "CARTÓN", 12, 38)}</statement>'
        f'<value name="IF8">{has_kw("ORG")}</value>'
        f'<statement name="DO8">{set_mat("ORGÁNICO COMPOSTABLE", "ORGÁNICO", 10, 25)}</statement>'
        f'<statement name="ELSE">{set_mat("MATERIAL EVALUADO · NTP 900.058", "RESIDUO", 15, 45)}</statement></block>'
    )

    estado_if = (
        f'<block type="controls_if" id="{bid("est")}"><mutation elseif="2" else="1"></mutation>'
        f'<value name="IF0">{blk_or(blk_or(has_kw("GRASA"), has_kw("ACEITE")), has_kw("IRRECUPERABLE"))}</value>'
        f'<statement name="DO0">{blk_chain([blk_set_prop("Label", "lblEstadoLimpieza", "Text", blk_text("⚠️ Estado: CONTAMINADO CON GRASA/ACEITE (No reciclable)")), blk_set_prop("Label", "lblEstadoLimpieza", "TextColor", blk_color([198, 40, 40])), blk_set_var("global gPuntosActuales", blk_num(5)), blk_set_var("global gCO2Actual", blk_num(5))])}</statement>'
        f'<value name="IF1">{has_kw("ENJUAG")}</value>'
        f'<statement name="DO1">{blk_chain([blk_set_prop("Label", "lblEstadoLimpieza", "Text", blk_text("💧 Estado: REQUIERE ENJUAGUE Y SECADO PREVIO")), blk_set_prop("Label", "lblEstadoLimpieza", "TextColor", blk_color([21, 101, 192]))])}</statement>'
        f'<value name="IF2">{blk_or(has_kw("SEPARAR"), has_kw("TAPA"))}</value>'
        f'<statement name="DO2">{blk_chain([blk_set_prop("Label", "lblEstadoLimpieza", "Text", blk_text("🔧 Estado: SEPARAR PIEZAS (Tapa PEAD / Sorbete)")), blk_set_prop("Label", "lblEstadoLimpieza", "TextColor", blk_color([106, 27, 154]))])}</statement>'
        f'<statement name="ELSE">{blk_chain([blk_set_prop("Label", "lblEstadoLimpieza", "Text", blk_text("✅ Estado: APTO PARA SEGREGACIÓN DIRECTA")), blk_set_prop("Label", "lblEstadoLimpieza", "TextColor", blk_color([46, 125, 50]))])}</statement></block>'
    )

    proc_clasificar = blk_def_proc(
        "procClasificarMaterialYEstado",
        ["textoEvaluar"],
        blk_chain([
            mat_if,
            estado_if,
            blk_set_prop("Label", "lblObjetoDetectado", "Text", blk_join([blk_text("Detectado: "), blk_get("global gMaterialActual"), blk_text(" → "), blk_get("global gTachoActual")])),
            blk_set_prop("Label", "lblImpactoCO2", "Text", blk_join([blk_text("🌍 Impacto: +"), blk_get("global gPuntosActuales"), blk_text(" pts · "), blk_get("global gCO2Actual"), blk_text(" g CO2 evitado")])),
        ]),
        x=1680, y=280,
    )

    # Procedimiento procAnalizarImagen(rutaImagen)
    prompt_dinamico = blk_join([
        blk_text("Analiza este residuo en modo "),
        f'<block type="controls_choose" id="{bid("ch")}">'
        f'<value name="TEST">{blk_get_prop("Switch", "swModoCampus", "On")}</value>'
        f'<value name="THENRETURN">{blk_text("CAMPUS NO MUNICIPAL (7 colores: BLANCO plastico, AZUL papel/carton, AMARILLO metal, PLOMO vidrio, MARRON organico, ROJO peligroso, NEGRO no aprovechable, PUNTO_RAEE electronicos)")}</value>'
        f'<value name="ELSERETURN">{blk_text("MUNICIPAL HOGAR (4 colores: VERDE aprovechables, MARRON organicos, NEGRO no aprovechables, ROJO peligrosos, PUNTO_RAEE electronicos)")}</value></block>',
        blk_text(". Clasifica material base (PET, PEAD, Tetrapak, RAEE, etc.), evalua suciedad/grasa y da pasos claros."),
    ])
    proc_analizar = blk_def_proc(
        "procAnalizarImagen",
        ["rutaImagen"],
        blk_chain([
            blk_set_prop("Image", "imgPreview", "Picture", blk_get("rutaImagen")),
            blk_method("Notifier", "Notifier1", "ShowProgressDialog", [
                blk_text("Clasificando material y normativa NTP 900.058..."),
                blk_text("EcoSort AI"),
            ]),
            blk_method("ChatBot", "ChatBot1", "ConverseWithImage", [prompt_dinamico, blk_get("rutaImagen")]),
        ]),
        x=520, y=280,
    )

    # Demo cíclica 4 casos reales NTP sensible a swModoCampus (PET #1+PEAD, Tetrapak, Pizza grasa, RAEE)
    def demo_case(tacho_lbl, badge, obj, estado, razon, pasos, rgb, txt_rgb, pts, co2, tacho_short):
        return blk_chain([
            blk_set_prop("VerticalArrangement", "vaBannerTacho", "BackgroundColor", blk_color(rgb)),
            blk_set_prop("Label", "lblTachoEtiqueta", "TextColor", blk_color(txt_rgb)),
            blk_set_prop("Label", "lblMaterialBadge", "TextColor", blk_color(txt_rgb)),
            blk_set_prop("Label", "lblTachoEtiqueta", "Text", blk_text(tacho_lbl)),
            blk_set_prop("Label", "lblMaterialBadge", "Text", blk_text(badge)),
            blk_set_prop("Label", "lblObjetoDetectado", "Text", blk_text(obj)),
            blk_set_prop("Label", "lblEstadoLimpieza", "Text", blk_text(estado)),
            blk_set_prop("Label", "lblEstadoLimpieza", "TextColor", blk_color([46, 125, 50] if pts >= 15 else [198, 40, 40])),
            blk_set_prop("Label", "lblRazonamiento", "Text", blk_text(razon)),
            blk_set_prop("Label", "lblPasosAccion", "Text", blk_text(pasos)),
            blk_set_prop("Label", "lblImpactoCO2", "Text", blk_text(f"🌍 Impacto: +{pts} pts · {co2} g CO2 evitado")),
            blk_set_var("global gUltimoTextoVoz", blk_text(f"{tacho_lbl}. {razon} {pasos}")),
            blk_call_proc("procGuardarImpacto", [("etiqueta", blk_text(f"[{tacho_short}] {obj}")), ("puntos", blk_num(pts)), ("co2", blk_num(co2))]),
            switch_view("vaResultado"),
        ])

    case0_muni = demo_case(
        "TACHO VERDE · APROVECHABLES",
        "PLÁSTICO PET (#1) + TAPA PEAD (#2) · 97%",
        "Botella transparente de bebida con tapa rosca",
        "💧 Estado: REQUIERE ENJUAGUE",
        "Razonamiento: El cuerpo es tereftalato de polietileno (#1 PET) y la tapa es polietileno de alta densidad (#2 PEAD); ambos son reciclables si se retira el líquido residual.",
        "Pasos:\n1. Vacía por completo y enjuaga.\n2. Aplasta longitudinalmente con tapa.\n3. Deposita en TACHO VERDE.",
        [46, 125, 50], [255, 255, 255], 15, 62, "VERDE",
    )
    case0_camp = demo_case(
        "TACHO BLANCO · PLÁSTICOS (CAMPUS 7C)",
        "PLÁSTICO PET (#1) + TAPA PEAD (#2) · 97%",
        "Botella transparente de bebida con tapa rosca",
        "💧 Estado: REQUIERE ENJUAGUE",
        "Razonamiento: En ámbito No Municipal (NTP 900.058 Campus 7 colores), los polímeros #1 PET y #2 PEAD se segregan en el contenedor BLANCO exclusivo para plásticos.",
        "Pasos:\n1. Vacía por completo y enjuaga.\n2. Aplasta con tapa.\n3. Deposita en TACHO BLANCO.",
        [245, 245, 245], [17, 24, 39], 15, 62, "BLANCO",
    )
    case0 = (
        f'<block type="controls_if" id="{bid("c0m")}"><mutation else="1"></mutation>'
        f'<value name="IF0">{blk_get_prop("Switch", "swModoCampus", "On")}</value>'
        f'<statement name="DO0">{case0_camp}</statement>'
        f'<statement name="ELSE">{case0_muni}</statement></block>'
    )

    case1_muni = demo_case(
        "TACHO VERDE · APROVECHABLES",
        "MULTICAPA TETRAPAK · C/PAP (84) · 96%",
        "Caja multicapa Tetrapak con sorbete",
        "💧 Estado: REQUIERE ENJUAGUE",
        "Razonamiento: Envase compuesto por 75% cartón, 20% polietileno y 5% aluminio. Es aprovechable si se elimina el líquido residual para evitar fermentación.",
        "Pasos:\n1. Retira sorbete plástico.\n2. Enjuaga con mínima agua y escurre.\n3. Aplasta y deposita en TACHO VERDE.",
        [46, 125, 50], [255, 255, 255], 15, 48, "VERDE",
    )
    case1_camp = demo_case(
        "TACHO AZUL · PAPEL Y CARTÓN (CAMPUS 7C)",
        "MULTICAPA TETRAPAK · C/PAP (84) · 96%",
        "Caja multicapa Tetrapak con sorbete",
        "💧 Estado: REQUIERE ENJUAGUE",
        "Razonamiento: Envase de base celulósica (75% cartón). En modo Campus 7 colores, el cartón/multicapa limpio se segrega en el contenedor AZUL.",
        "Pasos:\n1. Retira sorbete plástico.\n2. Enjuaga y aplasta.\n3. Deposita en TACHO AZUL.",
        [21, 101, 192], [255, 255, 255], 15, 48, "AZUL",
    )
    case1 = (
        f'<block type="controls_if" id="{bid("c1m")}"><mutation else="1"></mutation>'
        f'<value name="IF0">{blk_get_prop("Switch", "swModoCampus", "On")}</value>'
        f'<statement name="DO0">{case1_camp}</statement>'
        f'<statement name="ELSE">{case1_muni}</statement></block>'
    )

    case2 = demo_case(
        "TACHO NEGRO · NO APROVECHABLES",
        "CARTÓN CON GRASA · PAP (20) · 94%",
        "Caja de pizza contaminada con aceite",
        "⚠️ Estado: CONTAMINADO IRRECUPERABLE",
        "Razonamiento: Aunque es cartón corrugado, los lípidos impregnados arruinan el pulpeo industrial de celulosa y cambian su destino de reciclable a NEGRO.",
        "Pasos:\n1. Corta la tapa superior solo si está 100% limpia.\n2. Desecha la base grasosa en TACHO NEGRO.",
        [33, 33, 33], [255, 255, 255], 5, 5, "NEGRO",
    )
    case3 = demo_case(
        "PUNTO DE ACOPIO RAEE OFICIAL",
        "RAEE · D.S. 009-2019-MINAM · 98%",
        "Cargador USB deteriorado y cable",
        "🔧 Estado: RIESGO ESPECIAL ELECTRÓNICO",
        "Razonamiento: Contiene tarjeta electrónica, soldaduras y cobre recubierto en PVC. No debe ir al camión compactador municipal.",
        "Pasos:\n1. Enrolla el cable sin exponer filamentos.\n2. Entrega en Punto de Acopio RAEE autorizado.",
        [106, 27, 154], [255, 255, 255], 30, 140, "RAEE",
    )

    demo_if = (
        f'<block type="controls_if" id="{bid("dif")}"><mutation elseif="2" else="1"></mutation>'
        f'<value name="IF0">{blk_cmp("EQ", blk_get("global gDemoIdx"), blk_num(0))}</value>'
        f'<statement name="DO0">{blk_chain([blk_set_var("global gDemoIdx", blk_num(1)), case0])}</statement>'
        f'<value name="IF1">{blk_cmp("EQ", blk_get("global gDemoIdx"), blk_num(1))}</value>'
        f'<statement name="DO1">{blk_chain([blk_set_var("global gDemoIdx", blk_num(2)), case1])}</statement>'
        f'<value name="IF2">{blk_cmp("EQ", blk_get("global gDemoIdx"), blk_num(2))}</value>'
        f'<statement name="DO2">{blk_chain([blk_set_var("global gDemoIdx", blk_num(3)), case2])}</statement>'
        f'<statement name="ELSE">{blk_chain([blk_set_var("global gDemoIdx", blk_num(0)), case3])}</statement></block>'
    )

    # Manejador Web1.GotText (JSON estructurado del Cloudflare Worker)
    web_dict_var = "webDict"
    web_got_text = blk_event("Web", "Web1", "GotText", blk_chain([
        blk_method("Notifier", "Notifier1", "DismissProgressDialog"),
        f'<block type="controls_if" id="{bid("w200")}"><mutation else="1"></mutation>'
        f'<value name="IF0">{blk_cmp("EQ", blk_get("responseCode"), blk_num(200))}</value>'
        f'<statement name="DO0">'
        f'<block type="local_declaration_statement" id="{bid("wloc")}">'
        f'<mutation><localname name="{web_dict_var}"></localname></mutation>'
        f'<field name="VAR0">{web_dict_var}</field>'
        f'<value name="DECL0">{blk_method("Web", "Web1", "JsonTextDecodeWithDictionaries", [blk_get("responseContent")], has_return=True)}</value>'
        f'<statement name="STACK">{blk_chain([blk_call_proc("procPintarBannerNTP", [("textoEvaluar", blk_dict_get(blk_get(web_dict_var), "tacho_color", blk_text("VERDE")))]), blk_call_proc("procClasificarMaterialYEstado", [("textoEvaluar", blk_join([blk_dict_get(blk_get(web_dict_var), "material_base", blk_text("RESIDUO")), blk_text(" "), blk_dict_get(blk_get(web_dict_var), "estado", blk_text("LIMPIO"))]))]), blk_set_prop("Label", "lblTachoEtiqueta", "Text", blk_dict_get(blk_get(web_dict_var), "tacho_etiqueta", blk_text("TACHO NTP 900.058"))), blk_set_prop("Label", "lblObjetoDetectado", "Text", blk_dict_get(blk_get(web_dict_var), "objeto", blk_text("Residuo"))), blk_set_prop("Label", "lblRazonamiento", "Text", blk_dict_get(blk_get(web_dict_var), "razonamiento", blk_text(""))), blk_set_prop("Label", "lblPasosAccion", "Text", blk_dict_get(blk_get(web_dict_var), "pasos_texto", blk_text(""))), blk_set_var("global gUltimoTextoVoz", blk_join([blk_dict_get(blk_get(web_dict_var), "tacho_etiqueta", blk_text("")), blk_text(". "), blk_dict_get(blk_get(web_dict_var), "razonamiento", blk_text(""))])), blk_call_proc("procGuardarImpacto", [("etiqueta", blk_join([blk_text("["), blk_get("global gTachoActual"), blk_text(" · "), blk_get("global gMaterialActual"), blk_text("] "), blk_dict_get(blk_get(web_dict_var), "objeto", blk_text("Cloud"))])), ("puntos", blk_dict_get(blk_get(web_dict_var), "eco_puntos", blk_num(15))), ("co2", blk_dict_get(blk_get(web_dict_var), "co2_evitado_g", blk_num(45)))]), switch_view("vaResultado")])}</statement></block>'
        f'</statement>'
        f'<statement name="ELSE">{blk_method("Notifier", "Notifier1", "ShowAlert", [blk_join([blk_text("Error Proxy Worker (HTTP "), blk_get("responseCode"), blk_text(")")])])}</statement></block>',
    ]), 1120, 620)

    blocks = [
        # Variables globales
        blk_global("gPuntos", blk_num(0), 20, 20),
        blk_global("gCO2", blk_num(0), 220, 20),
        blk_global("gHistorial", f'<block type="lists_create_with" id="{bid("elst")}"><mutation items="0"></mutation></block>', 420, 20),
        blk_global("gDemoIdx", blk_num(0), 680, 20),
        blk_global("gUltimoTextoVoz", blk_text(""), 880, 20),
        blk_global("gTachoActual", blk_text("VERDE"), 1140, 20),
        blk_global("gMaterialActual", blk_text("PET #1"), 1380, 20),
        blk_global("gPuntosActuales", blk_num(15), 1640, 20),
        blk_global("gCO2Actual", blk_num(45), 1880, 20),

        # Screen1.Initialize
        blk_event("Form", "Screen1", "Initialize", blk_chain([
            blk_set_var("global gPuntos", blk_method("TinyDB", "TinyDB1", "GetValue", [blk_text("total_puntos"), blk_num(0)], has_return=True)),
            blk_set_var("global gCO2", blk_method("TinyDB", "TinyDB1", "GetValue", [blk_text("total_co2_g"), blk_num(0)], has_return=True)),
            blk_set_var("global gHistorial", blk_method("TinyDB", "TinyDB1", "GetValue", [blk_text("historial_items"), f'<block type="lists_create_with" id="{bid("elst2")}"><mutation items="0"></mutation></block>'], has_return=True)),
            blk_set_prop("Label", "lblEcoPuntos", "Text", blk_join([blk_text("  🌱 "), blk_get("global gPuntos"), blk_text(" pts  ")])),
            blk_set_prop("Label", "lblResumenTotal", "Text", blk_join([blk_text("🌱 "), blk_get("global gPuntos"), blk_text(" pts · "), blk_get("global gCO2"), blk_text(" g CO2 evitado")])),
            blk_set_prop("ListView", "lvHistorial", "Elements", blk_get("global gHistorial")),
        ]), 20, 90),

        # Procedimientos reutilizables
        proc_guardar,
        proc_analizar,
        proc_pintar_banner,
        proc_clasificar,

        # Eventos de captura (Cámara y Galería)
        blk_event("Button", "btnCamara", "Click", blk_method("Camera", "Camera1", "TakePicture"), 20, 620),
        blk_event("Camera", "Camera1", "AfterPicture", blk_call_proc("procAnalizarImagen", [("rutaImagen", blk_get("image"))]), 260, 620),
        blk_event("Button", "btnGaleria", "Click", blk_method("ImagePicker", "ImagePicker1", "Open"), 20, 720),
        blk_event("ImagePicker", "ImagePicker1", "AfterPicking", blk_call_proc("procAnalizarImagen", [("rutaImagen", blk_get_prop("ImagePicker", "ImagePicker1", "Selection"))]), 260, 720),

        # Respuesta IA multimodal (ChatBot1.GotResponse + ErrorOccurred)
        blk_event("ChatBot", "ChatBot1", "GotResponse", blk_chain([
            blk_method("Notifier", "Notifier1", "DismissProgressDialog"),
            blk_call_proc("procPintarBannerNTP", [("textoEvaluar", blk_get("responseText"))]),
            blk_call_proc("procClasificarMaterialYEstado", [("textoEvaluar", blk_get("responseText"))]),
            blk_set_prop("Label", "lblRazonamiento", "Text", blk_get("responseText")),
            blk_set_prop("Label", "lblPasosAccion", "Text", blk_text("Sigue las indicaciones anteriores para una disposición correcta.")),
            blk_set_var("global gUltimoTextoVoz", blk_get("responseText")),
            blk_call_proc("procGuardarImpacto", [
                ("etiqueta", blk_join([blk_text("["), blk_get("global gTachoActual"), blk_text("] "), blk_get("global gMaterialActual")])),
                ("puntos", blk_get("global gPuntosActuales")),
                ("co2", blk_get("global gCO2Actual")),
            ]),
            switch_view("vaResultado"),
        ]), 580, 620),

        blk_event("ChatBot", "ChatBot1", "ErrorOccurred", blk_chain([
            blk_method("Notifier", "Notifier1", "DismissProgressDialog"),
            blk_method("Notifier", "Notifier1", "ShowAlert", [blk_join([blk_text("Error IA ("), blk_get("responseCode"), blk_text("): "), blk_get("responseText")])]),
        ]), 580, 1080),

        # Web1 Proxy Cloud (GotText + TimedOut)
        web_got_text,
        blk_event("Web", "Web1", "TimedOut", blk_chain([
            blk_method("Notifier", "Notifier1", "DismissProgressDialog"),
            blk_method("Notifier", "Notifier1", "ShowAlert", [blk_text("Tiempo de espera agotado al conectar con Proxy Worker")]),
        ]), 1120, 1180),

        # Botón Demo 4 casos NTP sensibles a Campus 7C
        blk_event("Button", "btnProbarDemo", "Click", demo_if, 20, 840),

        # Voz accesible, ListView táctil y navegación entre vistas virtuales
        blk_event("ListView", "lvHistorial", "AfterPicking", blk_method("TextToSpeech", "TextToSpeech1", "Speak", [blk_get_prop("ListView", "lvHistorial", "Selection")]), 580, 1450),
        blk_event("Button", "btnLeerVoz", "Click", blk_method("TextToSpeech", "TextToSpeech1", "Speak", [blk_get("global gUltimoTextoVoz")]), 20, 1450),
        blk_event("Button", "btnNuevoEscaneo", "Click", switch_view("vaEscaneo"), 340, 1450),
        blk_event("Button", "btnVerHistorial", "Click", switch_view("vaHistorial"), 940, 1450),
        blk_event("Button", "btnVolverInicio", "Click", switch_view("vaEscaneo"), 1240, 1450),
        blk_event("Button", "btnLimpiarHistorial", "Click", blk_chain([
            blk_method("TinyDB", "TinyDB1", "ClearAll"),
            blk_set_var("global gPuntos", blk_num(0)),
            blk_set_var("global gCO2", blk_num(0)),
            blk_set_var("global gHistorial", f'<block type="lists_create_with" id="{bid("elst3")}"><mutation items="0"></mutation></block>'),
            blk_set_prop("Label", "lblEcoPuntos", "Text", blk_text("  🌱 0 pts  ")),
            blk_set_prop("Label", "lblResumenTotal", "Text", blk_text("🌱 Semilla Circular · 0 pts · 0 g CO2")),
            blk_set_prop("ListView", "lvHistorial", "Elements", blk_get("global gHistorial")),
            blk_method("Notifier", "Notifier1", "ShowAlert", [blk_text("Historial reiniciado")]),
        ]), 20, 1580),
    ]

    xml_str = (
        '<xml xmlns="https://developers.google.com/blockly/xml">\n'
        + "\n".join(blocks)
        + '\n<yacodeblocks ya-version="233" language-version="37"></yacodeblocks>\n</xml>\n'
    )
    # Validar que el XML esté 100% bien formado antes de escribir el .aia
    ET.fromstring(xml_str)
    return xml_str


def main():
    OUT_AIA.parent.mkdir(parents=True, exist_ok=True)
    props = "\n".join([
        "main=appinventor.ai_aronemilio.EcoSortAI_MVP.Screen1",
        "name=EcoSortAI_MVP",
        "assets=../assets",
        "source=../src",
        "build=../build",
        "versioncode=1",
        "versionname=1.0",
        "useslocation=False",
        "sizing=Responsive",
        "showlistsasjson=True",
        "tutorialurl=",
        "subsetjson=",
        "actionbar=True",
        "theme=AppTheme.Light.DarkActionBar",
        "color.primary=&HFF1B5E20",
        "color.primary.dark=&HFF124116",
        "color.accent=&HFF2E7D32",
    ]) + "\n"

    scm = build_scm()
    bky = build_bky()

    with zipfile.ZipFile(OUT_AIA, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("youngandroidproject/project.properties", props)
        zf.writestr("src/appinventor/ai_aronemilio/EcoSortAI_MVP/Screen1.scm", scm)
        zf.writestr("src/appinventor/ai_aronemilio/EcoSortAI_MVP/Screen1.bky", bky)
        logo_path = ROOT / "assets" / "logo_512.png"
        if logo_path.exists():
            zf.write(logo_path, "assets/logo_512.png")

    print(f"Generado: {OUT_AIA} ({OUT_AIA.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
