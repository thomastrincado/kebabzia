# Kebabzia

Web satírica estática (kebabzia.com). Todo el contenido es ficción humorística.

- `build.py`: contenido y plantillas. Genera `public/` y `worker.js` (el sitio embebido en un Worker).
- `articulos.py`: segunda tanda de artículos, que `build.py` intercala.
- `fotos.py`: pies y escenas de las fotos. `python3 fotos.py` genera con fal.run las que falten en `static/`.
- `static/`: CSS, favicon e imágenes. El Worker embebe HTML y CSS; las `.jpg` se sirven como assets desde `public/`.
- `og.js`: genera las imágenes para redes (`static/og-*.jpg`, 1200x630) con Playwright.
- Publicar: `python3 build.py && node og.js && python3 build.py && npx wrangler deploy`
