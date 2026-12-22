# Kebabzia

Web satírica estática (kebabzia.com). Todo el contenido es ficción humorística.

- `build.py`: contenido y plantillas. Genera `public/` y `worker.js` (el sitio embebido en un Worker).
- `static/`: CSS y favicon.
- Publicar: `python3 build.py && npx wrangler deploy`
