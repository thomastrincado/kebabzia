// Genera las imágenes para redes (1200x630) en static/og-<slug>.jpg a partir de public/*.html.
// Uso: python3 build.py && node og.js && python3 build.py
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const des = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
const meta = (html, prop) => {
  const m = html.match(new RegExp(`<meta property="${prop}" content="([^"]*)"`));
  return m ? des(m[1]) : "";
};

const plantilla = (seccion, titulo, foto, rotulo) => `<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;background:#fbf6ec;color:#1d1a16;font-family:Georgia,"Times New Roman",serif;display:flex;flex-direction:column}
.aviso{background:#b3261e;color:#fff;font:700 20px/1 system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;text-align:center;padding:12px}
.cab{display:flex;align-items:baseline;justify-content:space-between;margin:26px 64px 0;padding-bottom:14px;border-bottom:6px double #1d1a16}
.logo{font-size:64px;font-weight:700;letter-spacing:-2px;line-height:1}
.logo b{color:#b3261e}
.lema{font-style:italic;font-size:24px;color:#6b6258}
.fila{flex:1;display:flex;min-height:0}
.marcofoto{position:relative;width:430px;margin:26px 64px 26px 0;overflow:hidden}
.marcofoto img{width:100%;height:100%;object-fit:cover;object-position:50% 20%;display:block}
.marcofoto span{position:absolute;left:0;right:0;bottom:0;background:rgba(29,26,22,.82);color:#fff;font:600 18px/1 system-ui,sans-serif;padding:10px 12px;text-align:center}
.cuerpo{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center;padding:26px 64px;overflow:hidden}
.sec{font:700 22px/1 system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#b3261e;margin-bottom:18px}
h1{font-weight:700;line-height:1.1;letter-spacing:-1px}
.pie{display:flex;justify-content:space-between;margin:0 64px 26px;padding-top:14px;border-top:2px solid #1d1a16;font:600 22px/1 system-ui,sans-serif;color:#6b6258}
</style></head><body>
<div class="aviso">Sátira</div>
<div class="cab"><div class="logo"><b>K</b>ebabzia</div><div class="lema">Revista online para el emprendedor del kebab</div></div>
<div class="fila"><div class="cuerpo"><div class="sec">${esc(seccion)}</div><h1 id="t">${esc(titulo)}</h1></div>${foto ? `<div class="marcofoto"><img src="${foto}"><span>${rotulo}</span></div>` : ""}</div>
<div class="pie"><span>kebabzia.com</span><span>«Todo es legal, pero lo hemos sumado»</span></div>
</body></html>`;

(async () => {
  const pub = path.join(__dirname, "public");
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  for (const f of fs.readdirSync(pub).filter((x) => x.endsWith(".html") && x !== "404.html")) {
    const html = fs.readFileSync(path.join(pub, f), "utf8");
    const img = meta(html, "og:image").split("/").pop().split("?")[0];
    const hero = meta(html, "kebabzia:hero");
    const rotulo = /ficticio/.test(html.match(/<figcaption>(.*?)<\/figcaption>/)?.[1] || "") ? "Personaje ficticio. Imagen generada." : "Imagen generada.";
    const foto = hero ? "data:image/jpeg;base64," + fs.readFileSync(path.join(__dirname, "static", hero)).toString("base64") : "";
    await page.setContent(plantilla(meta(html, "article:section"), meta(html, "og:title"), foto, rotulo));
    // Ajusta el cuerpo del titular al hueco disponible.
    await page.evaluate(() => {
      const t = document.getElementById("t");
      const caja = t.parentElement;
      let px = 78;
      do { t.style.fontSize = px + "px"; px -= 2; } while (caja.scrollHeight > caja.clientHeight && px > 30);
    });
    await page.screenshot({ path: path.join(__dirname, "static", img), type: "jpeg", quality: 68 });
    console.log(img);
  }
  await browser.close();
})();
