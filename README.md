# ♻️ EcoSort AI — Separación Inteligente de Residuos (MVP MIT App Inventor)

Aplicación móvil ligera desarrollada en **MIT App Inventor** que integra **Visión Computacional**, **Clasificación Normativa (`NTP 900.058:2019` - INACAL Perú)** y **Razonamiento Ambiental Multimodal** bajo arquitectura **Ponytail** (cero *polling*, flujo 100% reactivo por eventos y consumo mínimo de RAM/red).

---

## 🎯 Propósito del MVP
Resolver la segregación incorrecta de empaques complejos, multicapa y residuos especiales (PET, PEAD, PP, Tetrapak, cartón contaminado, orgánicos, peligrosos y RAEE) mediante una fotografía desde el celular:
1. **Visión:** Detecta materiales compuestos (ej. caja Tetrapak + tapa PEAD + sorbete), códigos RIC (`#1`–`#7`) y nivel real de suciedad/grasa.
2. **Clasificación:** Categoriza el material base, su estado de contaminación y asigna el **contenedor oficial NTP 900.058:2019** tanto en **Ámbito Municipal (4 colores)** como **No Municipal / Campus (7 colores)** o **Punto RAEE**.
3. **Razonamiento:** Deduce si la contaminación invalida el reciclaje (ej. cartón con grasa pasa de reciclable a no aprovechable), dicta los pasos exactos de desensamble/limpieza previa y calcula gramos de $\text{CO}_2\text{e}$ evitados + `EcoPuntos`.

---

## 🗂️ Estructura del Repositorio

```text
EcoSort-AI/
├── README.md                          # Resumen ejecutivo y arranque rápido
├── CONTRIBUTING.md                    # Plan de delegación por roles (sin colisiones .aia)
├── backend/
│   ├── worker.js                      # Proxy Cloudflare Worker (oculta API Key + aplana JSON)
│   └── schema_prompt.json             # Contrato JSON (responseSchema) + System Prompt NTP
├── docs/
│   └── ESPECIFICACION_SDD_ECOSORT.md  # Diseño de pantallas, componentes, TinyDB y receta de bloques
└── qa/
    ├── matriz_pruebas_campo.csv       # 20 casos físicos de validación (PET, PEAD, Tetrapak, RAEE...)
    └── mock_responses.json            # Respuestas simuladas para probar UI sin gastar cuota API
```

---

## 🚀 Inicio Rápido (Flujo SDD)
1. **Contrato Congelado:** Ningún colaborador altera los nombres de claves JSON definidos en [docs/ESPECIFICACION_SDD_ECOSORT.md](./docs/ESPECIFICACION_SDD_ECOSORT.md).
2. **Backend Proxy (5 min):** Desplegar [backend/worker.js](./backend/worker.js) en Cloudflare Workers Free Tier y configurar el secreto `GEMINI_API_KEY`.
3. **Cliente Móvil (MIT App Inventor):** Seguir la jerarquía de componentes de `Screen1` y los bloques reactivos descritos en la especificación SDD + extensión `uk.co.metricrat.imagebase64v2.aix`.
4. **Validación QA:** Ejecutar los 20 ítems de [qa/matriz_pruebas_campo.csv](./qa/matriz_pruebas_campo.csv) registrando acierto y latencia (`< 3.0 s`).
