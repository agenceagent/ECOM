const { chromium } = require("playwright"); const fs = require("fs");
(async () => {
  const b = await chromium.launch();
  const png = async (svg, out, w, h) => { const p = await b.newPage({ viewport: { width: w, height: h } }); await p.setContent(`<style>*{margin:0}svg{display:block;width:${w}px;height:${h}px}</style>` + fs.readFileSync(svg, "utf8")); await p.screenshot({ path: out, omitBackground: true }); await p.close(); };
  const H = Math.round(1800 * 166 / 558);
  await png("logo-fonce.svg", "rideaux-du-soir-logo-fonce.png", 1800, H); await png("logo-clair.svg", "rideaux-du-soir-logo-clair.png", 1800, H); await png("favicon.svg", "rideaux-du-soir-favicon.png", 512, 512);
  const u = f => "data:image/png;base64," + fs.readFileSync(f).toString("base64"), j = "data:image/jpeg;base64," + fs.readFileSync("src.jpg").toString("base64");
  const p = await b.newPage({ viewport: { width: 1200, height: 760 }, deviceScaleFactor: 1 });
  await p.setContent(`<style>body{margin:0;font:13px sans-serif}div{display:flex;align-items:center;gap:40px;padding:16px 30px}</style>
  <div style="background:#F7F5F0"><span style="flex:none;width:560px;height:170px;background:url(${j}) -233px -429px"></span><img width=558 src="${u("rideaux-du-soir-logo-fonce.png")}"></div>
  <div style="background:#F7F5F0;border-top:1px solid #ccc">En-tête 180 px <img width=180 src="${u("rideaux-du-soir-logo-fonce.png")}"> mobile 130 px <img width=130 src="${u("rideaux-du-soir-logo-fonce.png")}"></div>
  <div style="background:#181715;color:#F7F5F0">Fond sombre <img width=400 src="${u("rideaux-du-soir-logo-clair.png")}"><img width=180 src="${u("rideaux-du-soir-logo-clair.png")}"></div>
  <div>Favicon <img width=160 src="${u("rideaux-du-soir-favicon.png")}"><img width=32 src="${u("rideaux-du-soir-favicon.png")}"><img width=16 src="${u("rideaux-du-soir-favicon.png")}"></div>`);
  await p.screenshot({ path: "controle.png" }); await b.close();
})();
