// Builds the public site (index.html, robots.txt, sitemap.xml) from src/game.html.
// src/game.html is the same file that is published as the claude.ai artifact.
import { readFileSync, writeFileSync } from "node:fs";

const SITE = "https://abdulhamidgg.github.io/baloracraft/";
const src = readFileSync(new URL("./src/game.html", import.meta.url), "utf8");

const cut = src.indexOf('<canvas id="game"');
if (cut < 0) throw new Error("canvas#game not found in src/game.html");
const headPart = src.slice(0, cut).replace(/<title>[^<]*<\/title>\s*/, "");
const bodyPart = src.slice(cut);

const desc = "Balora Craft — brauzerda va telefonda bepul o'ynaladigan 3D blok o'yini: qur, qazib ol, asbob yasa, Soyalar Qirolini yeng. O'zbek, rus va ingliz tillarida.";
const icon = "data:image/svg+xml," + encodeURIComponent(
  "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><path d='M32 4 58 18 32 32 6 18Z' fill='#74c365'/><path d='M6 18 32 32v28L6 46Z' fill='#8a5d3b'/><path d='M58 18 32 32v28l26-14Z' fill='#a8744a'/></svg>"
);

const html = `<!doctype html>
<html lang="uz">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Balora Craft — bepul 3D blok o'yini</title>
<meta name="description" content="${desc}">
<meta name="keywords" content="Balora Craft, Balora, blok o'yin, 3D o'yin, brauzer o'yini, bepul o'yin, sandbox, o'zbekcha o'yin">
<link rel="canonical" href="${SITE}">
<link rel="icon" href="${icon}">
<meta name="theme-color" content="#121733">
<meta property="og:type" content="website">
<meta property="og:title" content="Balora Craft">
<meta property="og:description" content="${desc}">
<meta property="og:url" content="${SITE}">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">${JSON.stringify({
  "@context": "https://schema.org",
  "@type": "VideoGame",
  name: "Balora Craft",
  url: SITE,
  description: desc,
  genre: ["Sandbox", "Adventure"],
  gamePlatform: ["Web browser", "Mobile"],
  inLanguage: ["uz", "ru", "en"],
  offers: { "@type": "Offer", price: "0", priceCurrency: "USD" }
})}</script>
${headPart.trim()}
</head>
<body>
<h1 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Balora Craft — bepul 3D blok o'yini</h1>
${bodyPart.trim()}
</body>
</html>
`;

writeFileSync(new URL("./index.html", import.meta.url), html);
writeFileSync(new URL("./robots.txt", import.meta.url), `User-agent: *\nAllow: /\nSitemap: ${SITE}sitemap.xml\n`);
writeFileSync(
  new URL("./sitemap.xml", import.meta.url),
  `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>${SITE}</loc><lastmod>${new Date().toISOString().slice(0, 10)}</lastmod></url>\n</urlset>\n`
);
console.log("Built index.html (" + html.length + " bytes), robots.txt, sitemap.xml");
