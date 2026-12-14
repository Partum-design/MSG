# MSG — Multiservicio del Golfo CME

Rediseño 2026 del sitio multisg.mx. Sitio estático (HTML/CSS/JS), listo para Vercel.

Los HTML se generan con `python3 build.py` (header, menú off-canvas, dock móvil y footer compartidos). Edita `build.py` y vuelve a correrlo.
Animaciones: GSAP + ScrollTrigger + Lenis, incluidos en `assets/vendor/`.

- `index.html` — Inicio
- `servicios.html` — Servicios, renta de maquinaria y trabajos realizados
- `contacto.html` — Contacto
- `assets/` — estilos, scripts, imágenes (WebP), logos, video del hero y PDFs (brochure y certificado ISO)
- `vercel.json` — URLs limpias (`/servicios`, `/contacto`) y caché de assets

Contenido tomado del sitio WordPress original (respaldo WPvivid del 14-12-2026).
