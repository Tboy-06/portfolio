# Aremu Oluwatobi, web developer

My portfolio: a single static page with the four projects I've built and the languages I use.

- **RUTE Trading** (personal project): [Tboy-06/RUTE-Trading](https://github.com/Tboy-06/RUTE-Trading)
- **Content Factory** (personal project): [Tboy-06/CONTENT-FACTORY](https://github.com/Tboy-06/CONTENT-FACTORY)
- **ThreatScan Pro** (final year project): [Tboy-06/for-now](https://github.com/Tboy-06/for-now)
- **FoodSnap** (final year project): [Tboy-06/FOODSNAP](https://github.com/Tboy-06/FOODSNAP)

## Run it

No build step. Open `index.html` in a browser, or serve the folder:

```
python -m http.server 8000
```

To host it free, turn on GitHub Pages for this repo (Settings > Pages > Deploy from branch `main`, folder `/`).

## Viewing it anywhere

`index.html` loads its screenshots from `shots/`, which works on GitHub Pages and when you open the folder locally.
Some viewers (such as Claude artifacts) block separate image files, so `standalone.html` has every screenshot built in and needs no other files.
After changing `index.html` or a screenshot, rebuild it:

```
python build.py
```

## What's in it

- `index.html`: the whole page (HTML, CSS and a small script)
- `standalone.html`: the same page with the screenshots embedded (made by `build.py`)
- `shots/`: screenshots of each app running locally, December 2026

Fonts come from Google Fonts (Funnel Display, Funnel Sans). Motion uses [anime.js](https://animejs.com) 4.5.0 from jsDelivr. The app switcher follows the Rubber Segment idea from [React Bits](https://reactbits.dev), the charts follow [Bklit](https://bklit.com), and the screenshot pagination follows [shadcn/ui](https://ui.shadcn.com).
