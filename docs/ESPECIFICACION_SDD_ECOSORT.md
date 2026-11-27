# Especificación Técnica Maestro (SDD) — EcoSort AI

Este documento rige el desarrollo paralelo de **EcoSort AI** bajo **Specification-Driven Development (SDD)**. Mientras todos los miembros respeten este contrato de datos y nombres de componentes, el backend, el diseño UI, la lógica de bloques y las pruebas QA avanzan en paralelo sin bloqueos.

---

## 1. Invariantes Normativos: NTP 900.058:2019 (INACAL Perú) + Régimen RAEE

### 1.1. Ámbito Municipal (`modo = "MUNICIPAL"` — 4 Colores Oficiales)
| `tacho_color` | `tacho_hex` | `texto_hex` | Destino Normativo | Materiales Base Típicos |
| :--- | :--- | :--- | :--- | :--- |
| `VERDE` | `#2E7D32` | `#FFFFFF` | Aprovechables | `PET`, `PEAD`, `PP`, `CARTON_PAPEL`, `TETRAPAK` (limpio), `VIDRIO`, `METAL` |
| `MARRON` | `#6D4C41` | `#FFFFFF` | Orgánicos | `ORGANICO` (restos de comida, cáscaras, poda, borra de café) |
| `NEGRO` | `#212121` | `#FFFFFF` | No Aprovechables | `NO_APROVECHABLE` (envolturas metalizadas snacks, tecnopor sucio, cartón con grasa, sanitarios) |
| `ROJO` | `#C62828` | `#FFFFFF` | Peligrosos | `PELIGROSO` (pilas, baterías hinchadas, medicinas vencidas, aerosoles químicos, luminarias) |

### 1.2. Ámbito No Municipal / Campus Educativo (`modo = "CAMPUS"` — 7 Colores Oficiales)
| `tacho_color` | `tacho_hex` | `texto_hex` | Destino Normativo |
| :--- | :--- | :--- | :--- |
| `BLANCO` | `#F5F5F5` | `#111827` | Plásticos aprovechables (`PET`, `PEAD`, `PP`, `PEBD`) |
| `AZUL` | `#1565C0` | `#FFFFFF` | Papel y cartón limpios (`CARTON_PAPEL`, `TETRAPAK` según gestor local) |
| `AMARILLO` | `#F9A825` | `#111827` | Metales (`METAL`: latas de aluminio, hojalata, conserva limpia) |
| `PLOMO` | `#616161` | `#FFFFFF` | Vidrio (`VIDRIO`: botellas/frascos enteros sin líquidos) |
| `MARRON` | `#6D4C41` | `#FFFFFF` | Orgánicos (`ORGANICO`) |
| `ROJO` | `#C62828` | `#FFFFFF` | Peligrosos (`PELIGROSO`) |
| `NEGRO` | `#212121` | `#FFFFFF` | No aprovechables (`NO_APROVECHABLE`) |

### 1.3. Regla Especial RAEE (`tacho_color = "PUNTO_RAEE"`, Hex `#6A1B9A`)
Los **Residuos de Aparatos Eléctricos y Electrónicos (`RAEE`)** (celulares, cargadores, cables USB, placas PCB, audífonos, pequeños electrodomésticos) **no deben ir al camión compactador municipal**. Según el D.S. N° 009-2019-MINAM, se clasifican como `PUNTO_RAEE` (*Punto de Acopio RAEE Autorizado*), salvo baterías de litio perforadas/hinchadas que exigen alerta inmediata `ROJO` (*Peligroso*).

---

## 2. Contrato de Comunicación HTTP (App Inventor ↔ Proxy Worker)

### 2.1. Petición desde MIT App Inventor (`Web1.PostText`)
- **Método:** `POST`
- **Header:** `Content-Type: application/json`
- **Payload JSON (3 claves):**
```json
{
  "modo": "MUNICIPAL",
  "mime": "image/jpeg",
  "imagen_b64": "<STRING_BASE64_SIN_PREFIJO_DATA_URI>"
}
```

### 2.2. Respuesta Plana Garantizada (`Web1.GotText` — HTTP 200)
El proxy entrega un **JSON plano de 1 solo nivel** para decodificarse directamente con un único bloque `Web1.JsonTextDecodeWithDictionaries`:
```json
{
  "ok": true,
  "objeto": "Botella transparente de bebida con tapa rosca azul",
  "material_base": "PET",
  "codigo_ric": "#1 PET",
  "confianza_pct": 96,
  "estado": "REQUIERE_ENJUAGUE",
  "es_reciclable": true,
  "tacho_color": "VERDE",
  "tacho_hex": "#2E7D32",
  "tacho_rgb": [46, 125, 50],
  "texto_hex": "#FFFFFF",
  "texto_rgb": [255, 255, 255],
  "tacho_etiqueta": "Tacho VERDE · Aprovechables (NTP Municipal)",
  "razonamiento": "El cuerpo es tereftalato de polietileno (#1 PET) y la tapa es polietileno de alta densidad (#2 PEAD); ambos son 100% reciclables si no contienen líquido azucarado residual.",
  "pasos_texto": "1. Vacía por completo el líquido restante.\n2. Enjuaga ligeramente y escurre.\n3. Aplasta la botella longitudinalmente y coloca la tapa para ahorrar volumen en el tacho VERDE.",
  "co2_evitado_g": 62,
  "eco_puntos": 15
}
```

---

## 3. Arquitectura en MIT App Inventor (Filosofía Ponytail)

### 3.1. Principios Obligatorios
1. **Monopantalla con Vistas Virtuales (`Screen1`):** Prohibido crear múltiples `Screens` pesadas; se usan 3 contenedores `VerticalArrangement` (`vaEscaneo`, `vaResultado`, `vaHistorial`) alternando su propiedad `.Visible` (`true`/`false`). Memoria RAM estable y transición instantánea (`0 ms`).
2. **Cero Polling (`0` componentes `Clock`):** Prohibido usar temporizadores para consultar estados. Todo el flujo responde a eventos nativos.
3. **Compresión Obligatoria Pre-Red:** La imagen capturada se redimensiona a `max 800 px` JPEG antes de codificar en Base64 (`~70–110 KB`), evitando `OutOfMemoryError` y reduciendo latencia a `< 2.5 s`.

### 3.2. Árbol de Componentes en `Screen1`
- **No visibles:**
  - `Camera1` (*Media*)
  - `ImagePicker1` (*Media*)
  - `ImageBase64_1` (*Extensión `uk.co.metricrat.imagebase64v2.aix`*)
  - `Web1` (*Connectivity* — `Timeout = 15000`)
  - `TinyDB1` (*Storage* — `Namespace = "EcoSortDB"`)
  - `Notifier1` (*UserInterface*)
- **Visibles:**
  - `haHeader`: `lblTitulo` ("EcoSort AI"), `swModoCampus` (*Switch*: apagado = `MUNICIPAL`, encendido = `CAMPUS`), `lblEcoPuntos` ("🌱 0 pts").
  - `vaEscaneo` (*Vista 1*): `imgPreview` (`Height = 220px`, `ScalePictureToFit = true`), `btnCamara` ("📷 Escanear Residuo"), `btnGaleria` ("🖼️ Subir Foto"), `btnVerHistorial` ("📊 Mi Impacto").
  - `vaResultado` (*Vista 2*, inicialmente `Visible = false`):
    - `vaBannerTacho` (se pinta dinámicamente con `tacho_hex`): `lblTachoEtiqueta`, `lblMaterialBadge` (`material_base` + `codigo_ric` + `confianza_pct`).
    - `vaCardRazonamiento`: `lblObjetoDetectado`, `lblEstadoLimpieza`, `lblRazonamiento`, `lblPasosAccion`, `lblImpactoCO2`.
    - `btnNuevoEscaneo` ("🔄 Escanear otro").
  - `vaHistorial` (*Vista 3*, inicialmente `Visible = false`): `lblResumenTotal` (total $\text{CO}_2$ evitado y escaneos), `lvHistorial` (*ListView*), `btnVolverInicio`.

### 3.3. Claves de Persistencia en `TinyDB1`
- `"total_puntos"` *(Número, default `0`)*
- `"total_co2_g"` *(Número, default `0`)*
- `"historial_items"` *(Lista de cadenas formateadas: `"[VERDE] Botella PET (+15 pts · 62g CO2)"`)*

### 3.4. Cadena Exacta de Bloques (4 Eventos)
1. **`when btnCamara.Click`** → `call Camera1.TakePicture`.
2. **`when Camera1.AfterPicture (image)`**:
   - `set imgPreview.Picture to image`
   - `call Notifier1.ShowProgressDialog ("Analizando material y normativa NTP...", "EcoSort AI")`
   - `call ImageBase64_1.ResizeAndEncode (image, 800, 80)` *(o `ImageToBase64` sobre componente redimensionado)*.
3. **`when ImageBase64_1.AfterBase64 (base64String)`**:
   - `set Web1.Url to URL_CLOUDFLARE_WORKER`
   - `set Web1.RequestHeaders to make a list [ make a list ["Content-Type", "application/json"] ]`
   - `call Web1.PostText ( call Web1.JsonObjectEncode ( make a dictionary [ "modo": (if swModoCampus.On then "CAMPUS" else "MUNICIPAL"), "mime": "image/jpeg", "imagen_b64": base64String ] ) )`.
4. **`when Web1.GotText (url, responseCode, responseType, responseContent)`**:
   - `call Notifier1.DismissProgressDialog`
   - Si `responseCode = 200`:
     - `initialize local dict to call Web1.JsonTextDecodeWithDictionaries (responseContent)`
     - Pintar banner en un solo bloque nativo: `set vaBannerTacho.BackgroundColor to make color (get value for key "tacho_rgb" in dictionary dict)` y texto `set lblTachoEtiqueta.TextColor to make color (get value for key "texto_rgb" in dictionary dict)`.
     - Asignar textos a `lblTachoEtiqueta`, `lblMaterialBadge`, `lblRazonamiento`, `lblPasosAccion`.
     - Sumar `eco_puntos` y `co2_evitado_g` en `TinyDB1`, ocultar `vaEscaneo` y mostrar `vaResultado`.
   - Si `responseCode != 200`: `call Notifier1.ShowAlert ("Error de red o cuota API: " + responseCode)`.
