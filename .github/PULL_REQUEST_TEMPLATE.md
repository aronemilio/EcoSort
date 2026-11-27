## Rol y Paquete Entregado
- [ ] **Rol 1:** Backend IA / Prompt NTP (`backend/`)
- [ ] **Rol 2:** Diseño UI/UX y Assets optimizados (`assets/`)
- [ ] **Rol 3:** Bloques `TinyDB` / Gamificación exportados como PNG (`appinventor/bloques_png/`)
- [ ] **Rol 4:** Pruebas de campo y métricas (`qa/matriz_pruebas_campo.csv`)

## Checklist de Invariantes SDD (Ponytail)
- [ ] Respeta las claves exactas de `docs/ESPECIFICACION_SDD_ECOSORT.md`.
- [ ] Cero claves `GEMINI_API_KEY` en texto plano dentro del código.
- [ ] Imágenes en `assets/` optimizadas (`< 15 KB` íconos; `logo_512.png` `< 100 KB`).
- [ ] Sin componentes `Clock` haciendo *polling* en bloques exportados.
