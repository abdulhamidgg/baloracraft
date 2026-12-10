# Balora Craft

Brauzerda va telefonda o'ynaladigan bepul 3D blok o'yini.

- **O'ynash:** https://abdulhamidgg.github.io/baloracraft/
- **Tillar:** o'zbek, rus, ingliz

## Tuzilishi

- `src/game.html` — o'yinning o'zi. Shu fayl claude.ai artifakti sifatida ham e'lon qilingan.
- `build.mjs` — `src/game.html` dan sayt fayllarini yasaydi: `index.html`, `robots.txt`, `sitemap.xml`.

## Yangilash

```
node build.mjs
git add -A
git commit -m "Update game"
git push
```

GitHub Pages bir-ikki daqiqada saytni yangilaydi.

## Eslatma

"Do'stlar bilan o'ynash" faqat claude.ai ichida ishlaydi. Ochiq saytda o'yin yolg'iz rejimda to'liq ishlaydi.
