# Harikrishnan K — Train Portfolio

An interactive 3D train journey through Harikrishnan K's portfolio.

## Run locally

```sh
npm install
npm run dev
```

## Build

```sh
npm run build
```

Vite copies the assets in `public/` into `dist/`. The portfolio's WebGL scene and interface are served from those local assets.

## Content updates

The current content follows `public/resume.pdf`. Run `python update_resume_content.py` after editing the content script, then run `npm run build`. The 3D scene has four experience anchors and two project anchors; the cards can list more entries without adding scene anchors.

Run `python make_gallery.py` to regenerate the gallery artwork and thumbnails.
