/**
 * EcoSort AI — Proxy Serverless para MIT App Inventor (Cloudflare Worker)
 * - Protege GEMINI_API_KEY fuera del .apk
 * - Inyecta System Prompt normativo (NTP 900.058:2019 Perú + D.S. 009-2019-MINAM RAEE)
 * - Fuerza salida JSON determinista (responseSchema) y devuelve JSON plano + RGB nativo para bloques "make color"
 */

const PALETA_TACHOS = {
  VERDE:      { hex: "#2E7D32", rgb: [46, 125, 50],   txtHex: "#FFFFFF", txtRgb: [255, 255, 255] },
  MARRON:     { hex: "#6D4C41", rgb: [109, 76, 65],   txtHex: "#FFFFFF", txtRgb: [255, 255, 255] },
  NEGRO:      { hex: "#212121", rgb: [33, 33, 33],    txtHex: "#FFFFFF", txtRgb: [255, 255, 255] },
  ROJO:       { hex: "#C62828", rgb: [198, 40, 40],   txtHex: "#FFFFFF", txtRgb: [255, 255, 255] },
  BLANCO:     { hex: "#F5F5F5", rgb: [245, 245, 245], txtHex: "#111827", txtRgb: [17, 24, 39]   },
  AZUL:       { hex: "#1565C0", rgb: [21, 101, 192],  txtHex: "#FFFFFF", txtRgb: [255, 255, 255] },
  AMARILLO:   { hex: "#F9A825", rgb: [249, 168, 37],  txtHex: "#111827", txtRgb: [17, 24, 39]   },
  PLOMO:      { hex: "#616161", rgb: [97, 97, 97],    txtHex: "#FFFFFF", txtRgb: [255, 255, 255] },
  PUNTO_RAEE: { hex: "#6A1B9A", rgb: [106, 27, 154],  txtHex: "#FFFFFF", txtRgb: [255, 255, 255] }
};

const RESPONSE_SCHEMA = {
  type: "OBJECT",
  required: [
    "objeto", "material_base", "codigo_ric", "confianza_pct",
    "estado", "es_reciclable", "tacho_color", "tacho_etiqueta",
    "razonamiento", "pasos_lista", "co2_evitado_g", "eco_puntos"
  ],
  properties: {
    objeto:         { type: "STRING" },
    material_base:  { type: "STRING", enum: ["PET", "PEAD", "PP", "PEBD", "PS", "CARTON_PAPEL", "TETRAPAK", "VIDRIO", "METAL", "ORGANICO", "RAEE", "PELIGROSO", "MIXTO_NO_RECICLABLE"] },
    codigo_ric:     { type: "STRING" },
    confianza_pct:  { type: "INTEGER" },
    estado:         { type: "STRING", enum: ["LIMPIO", "REQUIERE_ENJUAGUE", "REQUIERE_DESENSAMBLE", "CONTAMINADO_IRRECUPERABLE", "RIESGO_ESPECIAL"] },
    es_reciclable:  { type: "BOOLEAN" },
    tacho_color:    { type: "STRING", enum: ["VERDE", "MARRON", "NEGRO", "ROJO", "BLANCO", "AZUL", "AMARILLO", "PLOMO", "PUNTO_RAEE"] },
    tacho_etiqueta: { type: "STRING" },
    razonamiento:   { type: "STRING" },
    pasos_lista:    { type: "ARRAY", items: { type: "STRING" } },
    co2_evitado_g:  { type: "INTEGER" },
    eco_puntos:     { type: "INTEGER" }
  }
};

function buildPrompt(modo) {
  const reglaColores = modo === "CAMPUS"
    ? "MODO NO MUNICIPAL / CAMPUS (NTP 900.058:2019 - 7 colores): BLANCO=Plásticos limpios (PET/PEAD/PP), AZUL=Papel y cartón limpio, AMARILLO=Metales/latas, PLOMO=Vidrio, MARRON=Orgánicos, ROJO=Peligrosos (pilas, baterías hinchadas, químicos, medicinas), NEGRO=No aprovechables (cartón con grasa, envolturas metalizadas de snacks, sanitarios)."
    : "MODO MUNICIPAL HOGAR (NTP 900.058:2019 - 4 colores): VERDE=Aprovechables (PET, PEAD, PP, cartón limpio, Tetrapak enjuagado, vidrio, latas), MARRON=Orgánicos, NEGRO=No aprovechables (envolturas metalizadas, cartón engrasado, tecnopor sucio, sanitarios), ROJO=Peligrosos (pilas, baterías hinchadas, fármacos, químicos).";

  return [
    "Eres EcoSort AI, auditor experto en ciencia de materiales y gestión de residuos en Perú.",
    reglaColores,
    "REGLA RAEE (D.S. 009-2019-MINAM): Cables, cargadores, celulares, placas PCB y aparatos electrónicos usan tacho_color='PUNTO_RAEE' (salvo batería de litio hinchada/perforada -> 'ROJO').",
    "RAZONAMIENTO OBLIGATORIO: 1) Identifica material principal y piezas secundarias (tapas PEAD, sorbetes, etiquetas). 2) Evalúa si restos de grasa, aceite o alimentos impiden su reciclaje cambiando su destino a NEGRO, o si basta enjuagarlo. 3) Redacta pasos concretos y breves en español."
  ].join("\n");
}

const MOCK_RESPONSE = {
  ok: true,
  objeto: "Caja multicapa Tetrapak de jugo con sorbete plástico",
  material_base: "TETRAPAK",
  codigo_ric: "C/PAP (84)",
  confianza_pct: 95,
  estado: "REQUIERE_ENJUAGUE",
  es_reciclable: true,
  tacho_color: "VERDE",
  tacho_hex: "#2E7D32",
  tacho_rgb: [46, 125, 50],
  texto_hex: "#FFFFFF",
  texto_rgb: [255, 255, 255],
  tacho_etiqueta: "Tacho VERDE · Aprovechables (NTP Municipal)",
  razonamiento: "Envase compuesto por cartón (75%), polietileno (20%) y aluminio (5%). Es aprovechable si se elimina el residuo azucarado interior que genera fermentación.",
  pasos_texto: "1. Retira el sorbete plástico y su funda.\n2. Enjuaga el interior con un chorro mínimo de agua y escurre.\n3. Aplasta la caja y deposítala en el tacho VERDE.",
  co2_evitado_g: 48,
  eco_puntos: 15
};

export default {
  async fetch(request, env) {
    const cors = {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
      "Content-Type": "application/json; charset=utf-8"
    };
    if (request.method === "OPTIONS") return new Response(null, { headers: cors });

    const url = new URL(request.url);
    if (url.searchParams.get("mock") === "1") {
      return new Response(JSON.stringify(MOCK_RESPONSE), { status: 200, headers: cors });
    }
    if (request.method !== "POST") {
      return new Response(JSON.stringify({ ok: false, error: "Usa HTTP POST o ?mock=1" }), { status: 405, headers: cors });
    }

    try {
      const body = await request.json();
      const modo = body.modo === "CAMPUS" ? "CAMPUS" : "MUNICIPAL";
      const mime = body.mime || "image/jpeg";
      const b64 = (body.imagen_b64 || "").replace(/^data:image\/\w+;base64,/, "");

      if (!b64) {
        return new Response(JSON.stringify({ ok: false, error: "Falta imagen_b64" }), { status: 400, headers: cors });
      }

      const geminiRes = await fetch(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "x-goog-api-key": env.GEMINI_API_KEY
          },
          body: JSON.stringify({
            contents: [{
              parts: [
                { text: buildPrompt(modo) },
                { inline_data: { mime_type: mime, data: b64 } }
              ]
            }],
            generationConfig: {
              temperature: 0.15,
              responseMimeType: "application/json",
              responseSchema: RESPONSE_SCHEMA
            }
          })
        }
      );

      if (!geminiRes.ok) {
        return new Response(JSON.stringify({ ok: false, error: `Gemini HTTP ${geminiRes.status}` }), { status: geminiRes.status, headers: cors });
      }

      const raw = await geminiRes.json();
      const text = raw?.candidates?.[0]?.content?.parts?.[0]?.text || "{}";
      const data = JSON.parse(text);
      const paleta = PALETA_TACHOS[data.tacho_color] || PALETA_TACHOS.NEGRO;
      const pasos = Array.isArray(data.pasos_lista)
        ? data.pasos_lista.map((p, i) => `${i + 1}. ${p}`).join("\n")
        : "1. Deposita en el contenedor indicado.";

      return new Response(JSON.stringify({
        ok: true,
        objeto: data.objeto,
        material_base: data.material_base,
        codigo_ric: data.codigo_ric,
        confianza_pct: data.confianza_pct,
        estado: data.estado,
        es_reciclable: data.es_reciclable,
        tacho_color: data.tacho_color,
        tacho_hex: paleta.hex,
        tacho_rgb: paleta.rgb,
        texto_hex: paleta.txtHex,
        texto_rgb: paleta.txtRgb,
        tacho_etiqueta: data.tacho_etiqueta,
        razonamiento: data.razonamiento,
        pasos_texto: pasos,
        co2_evitado_g: data.co2_evitado_g,
        eco_puntos: data.eco_puntos
      }), { status: 200, headers: cors });
    } catch (err) {
      return new Response(JSON.stringify({ ok: false, error: err.message }), { status: 500, headers: cors });
    }
  }
};
