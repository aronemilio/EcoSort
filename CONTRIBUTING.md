# Guía de Colaboración y Delegación de Tareas — EcoSort AI

> **Regla Crítica de MIT App Inventor:** La plataforma web de App Inventor **no soporta edición simultánea en tiempo real** sobre el mismo archivo `.aia`. Si dos personas abren y guardan el mismo proyecto a la vez, una sobrescribe y destruye los bloques de la otra.

Por ello, **EcoSort AI** divide el trabajo mediante **Specification-Driven Development (SDD)**: el contrato JSON de [docs/ESPECIFICACION_SDD_ECOSORT.md](./docs/ESPECIFICACION_SDD_ECOSORT.md) está congelado desde el Día 1 y cada colaborador trabaja en un **módulo 100% independiente**.

---

## 👥 Matriz de Roles y Tareas Delegables

| Rol | Responsable Sugerido | Módulo Asignado | ¿Toca el `.aia` Maestro? | Entregable Verificable (*Definition of Done*) |
| :--- | :--- | :--- | :--- | :--- |
| **Rol 0 — Arquitecto Líder & Integrador** | **Emi** | Proyecto `.aia` maestro, flujo `Camera → ImageBase64 → Web1` y compilación `.apk`. | **Sí (Único dueño)** | `.aia` consolidado sin errores, `0` componentes `Clock`, `.apk` firmado y funcional. |
| **Rol 1 — Especialista IA & Backend Proxy** | **Colaborador 1** | Ajuste de Prompt en AI Studio, despliegue de `backend/worker.js` y validación NTP. | **No** | URL pública HTTPS del Worker funcionando (`?mock=1` y `POST` real con latencia `< 2.5 s`). |
| **Rol 2 — Diseñador UI/UX & Kit Gráfico** | **Colaborador 2** | Prototipo visual en `.aia` separado (solo *Designer*), iconos optimizados y logo. | **No** (entrega assets + `.aia` visual) | Carpeta `assets/` (`PNG/WebP < 15 KB` c/u, icono `512×512`) y maqueta de tarjetas semaforizadas. |
| **Rol 3 — Desarrollador de Persistencia & Gamificación** | **Colaborador 3** | Lógica aislada de `TinyDB`, historial, cálculo de `EcoPuntos`/niveles y resumen $\text{CO}_2$. | **No** (entrega procedimientos vía *Backpack* / `.aia` auxiliar) | 3 procedimientos puros probados con `qa/mock_responses.json` (`guardarEscaneo`, `cargarHistorial`, `calcularNivel`). |
| **Rol 4 — Ingeniero QA de Campo & Pitch** | **Colaborador 4** *(o repartido entre 1–3)* | Pruebas físicas de los 20 residuos, métricas de acierto/latencia y sustentación. | **No** | `qa/matriz_pruebas_campo.csv` completada al 100% con fotos reales, `% Accuracy` y diapositivas/guion. |

*(Si el equipo es de 3 personas en total: Colaborador 1 asume **Rol 1 + mitad de QA**; Colaborador 2 asume **Rol 2 + Rol 3 + mitad de QA**).*

---

## 📋 Instrucciones Listas para Copiar y Enviar a cada Colaborador

### 🔹 Paquete para Colaborador 1: Backend IA y Calibración Normativa
1. Crear clave gratuita en **Google AI Studio** y probar el prompt de `backend/schema_prompt.json` subiendo 5 fotos difíciles (cartón con grasa, Tetrapak con sorbete, botella con aceite, cable USB y pila).
2. Crear cuenta gratuita en **Cloudflare Workers**, pegar `backend/worker.js`, guardar la variable secreta `GEMINI_API_KEY` y publicar la URL.
3. Verificar que `GET https://<tu-worker>.workers.dev/?mock=1` responda HTTP `200` y entregar esa URL a Emi para conectarla en `Web1.Url`.

### 🔹 Paquete para Colaborador 2: Diseño UI/UX y Recursos Ligeros
1. Diseñar el icono de la app (`512×512 px`) y 5 insignias minimalistas (`Verde`, `Marrón`, `Negro`, `Rojo`, `Punto RAEE`) pesando **menos de `15 KB` cada una** (regla de memoria de App Inventor: el `.aia` completo no debe superar `5 MB` de assets).
2. En su propia cuenta de MIT App Inventor, maquetar en `Screen1` únicamente los contenedores visuales (`vaEscaneo`, `vaResultado`, `vaHistorial`) respetando los nombres exactos de `docs/ESPECIFICACION_SDD_ECOSORT.md` y enviar el `.aia` de diseño a Emi.

### 🔹 Paquete para Colaborador 3: Módulo `TinyDB` y Gamificación
1. En un proyecto `.aia` independiente, importar un botón de prueba que cargue los 3 JSON de `qa/mock_responses.json`.
2. Programar procedimientos desacoplados (*Blocks* con entradas y salidas limpias, sin depender de variables globales sueltas):
   - `procGuardarImpacto(objeto, tacho_color, puntos, co2_g)` → actualiza `TinyDB1` (`total_puntos`, `total_co2_g`, `historial_items`).
   - `procObtenerRango(puntos)` → devuelve `"🌱 Semilla (0-49)"`, `"🌿 Reciclador Urbano (50-149)"` o `"🌳 Guardián Circular (150+)"`.
3. Exportar captura en alta resolución de los bloques (`Download Blocks as Image` — ¡App Inventor permite arrastrar ese PNG directamente al editor de bloques de Emi para importar el código intacto!).

> **Tip Pro de Integración en App Inventor (`PNG Block Import`):** Cuando los colaboradores usen clic derecho → **Download Blocks as Image** sobre un procedimiento o evento, el archivo `.png` generado guarda metadatos ocultos del código; Emi solo arrastra ese `.png` desde su PC al lienzo de bloques del `.aia` maestro y los bloques se importan instantáneamente sin usar herramientas externas.

### 🔹 Paquete para Colaborador 4: QA Experimental y Sustentación
1. Recolectar los 20 residuos cotidianos listados en `qa/matriz_pruebas_campo.csv`.
2. Apenas Emi libere el `.apk` v0.1, escanear los 20 objetos midiendo:
   - ¿Clasificó bien el material (`PET`, `PEAD`, `TETRAPAK`, `RAEE`)?
   - ¿Aplicó bien el razonamiento de suciedad (ej. caja de pizza engrasada → `NEGRO`)?
   - Tiempo en segundos desde la foto hasta la tarjeta pintada.
3. Construir la tabla de resultados experimentales (`Precisión %` y `Latencia media`) para la defensa del MVP.
