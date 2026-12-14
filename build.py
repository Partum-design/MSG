"""Genera index.html, servicios.html y contacto.html.

Uso: python3 build.py
Las piezas compartidas (head, preloader, header, menú off-canvas, dock móvil y footer)
viven aquí para no duplicarlas a mano.
"""
import os

OUT = os.path.dirname(os.path.abspath(__file__))

ARR = '<svg class="arr" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M7 17L17 7M8 7h9v9"/></svg>'
ARR2 = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M7 17L17 7M8 7h9v9"/></svg>'
UP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 19V5M5 12l7-7 7 7"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 22s-7-6.2-7-12a7 7 0 1 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>'
XI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M6 6l12 12M18 6L6 18"/></svg>'
GEAR = '/assets/logos/msg-icon-black.png'

PHONE1, PHONE2, EMAIL = '9381598801', '9381347062', 'gerenciacme@multisg.mx'
ADDRESS = 'Residencial San Miguel, Calle San Gabriel Norte, #3D1, C.P 24157'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Calle+San+Gabriel+Norte+3D1+Residencial+San+Miguel+24157+Ciudad+del+Carmen+Campeche'


def ol(text, cls='', fill=None):
    """Texto outline limpio (filtro SVG) con capa de relleno animable."""
    f = f' data-fill="{fill}"' if fill else ''
    return (f'<span class="ol {cls}"{f}><span class="ol-s">{text}</span>'
            f'<span class="ol-f" aria-hidden="true">{text}</span></span>')


SERVICES = [
    ('transporte', 'Transporte a y de frontera mexicana', 'transporte.webp',
     'Soluciones logísticas integrales para el transporte de materiales, equipos y maquinaria pesada hacia y desde la frontera mexicana.',
     ['En MSG ofrecemos soluciones logísticas integrales para el transporte de materiales, equipos y maquinaria pesada hacia y desde la frontera mexicana, asegurando un proceso ágil, seguro y eficiente, tanto para operaciones de importación como de exportación.']),
    ('gas-fuego', 'Sistemas de gas y fuego', 'gas-fuego.webp',
     'Monitoreo continuo de los procesos de cada instalación para activar alarmas de manera oportuna.',
     ['Nuestros sistemas de detección de gas y fuego están diseñados para monitorear continuamente los procesos de cada instalación. Su objetivo es activar alarmas de manera oportuna ante cualquier evento anómalo, ayudando a prevenir situaciones de riesgo.',
      'Son componentes esenciales para la seguridad, ya que protegen tanto instalaciones como activos y al personal, permitiendo anticiparse a eventos que puedan comprometer su integridad.']),
    ('deteccion', 'Sistemas de detección y alarma', 'deteccion.webp',
     'Detectan humo o fuego en sus fases más tempranas, permitiendo una reacción rápida.',
     ['Detectan humo o fuego en sus fases más tempranas, permitiendo una reacción rápida. Estos sistemas están pensados para facilitar la evacuación, activar protocolos de emergencia o iniciar la extinción del fuego, minimizando así posibles daños mayores.']),
    ('supresion', 'Sistemas de supresión de fuego a base de agentes', 'supresion.webp',
     'Agente limpio, CO₂ y espuma: soluciones específicas para cada tipo de riesgo.',
     ['Los sistemas de supresión de fuego a base de agentes ofrecen soluciones específicas para cada tipo de riesgo, utilizando tecnologías como agente limpio para áreas sensibles con equipos electrónicos, CO₂ para espacios no habitados mediante desplazamiento de oxígeno, y espuma para el control de incendios en zonas de almacenamiento de productos químicos, garantizando una respuesta eficaz y segura ante emergencias.']),
    ('contraincendio', 'Sistemas contraincendio', 'contraincendio.webp',
     'Equipos, dispositivos y bombas diseñados para detectar, contener y extinguir incendios.',
     ['Conjunto de equipos, dispositivos y bombas diseñados para detectar, contener y extinguir incendios. Protegen vidas y propiedades en instalaciones públicas o privadas, como fábricas, hospitales, centros comerciales o residencias. Son sistemas integrales que actúan con rapidez y eficacia para minimizar el impacto del fuego.']),
]


# ---------------------------------------------------------------- piezas compartidas
def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="es" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="/assets/img/hero-poster.jpg">
<meta name="theme-color" content="#070B18">
<link rel="icon" href="/assets/logos/favicon.png">
<link rel="apple-touch-icon" href="/assets/logos/favicon.png">
<script>
  (function (h) {{
    h.className = 'js';
    try {{ if (sessionStorage.getItem('msg-v')) h.classList.add('pl-quick'); }} catch (e) {{}}
  }})(document.documentElement);
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@300;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/styles.css">
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <filter id="msg-outline" x="-5%" y="-10%" width="110%" height="120%" color-interpolation-filters="sRGB">
    <feMorphology in="SourceGraphic" operator="dilate" radius="1.6" result="d"/>
    <feComposite in="d" in2="SourceAlpha" operator="out"/>
  </filter>
  <filter id="msg-outline-thin" x="-5%" y="-10%" width="110%" height="120%" color-interpolation-filters="sRGB">
    <feMorphology in="SourceGraphic" operator="dilate" radius="1" result="d"/>
    <feComposite in="d" in2="SourceAlpha" operator="out"/>
  </filter>
</svg>
<div class="preloader is-active" id="preloader" aria-hidden="true">
  <div class="pl-panels"><span></span><span></span><span></span><span></span><span></span></div>
  <div class="pl-inner">
    <div class="pl-top"><span>MSG — Multiservicio del Golfo CME</span><span>ISO 9001:2015</span></div>
    <div class="pl-center">
      <img class="pl-gear" src="{GEAR}" alt="">
      <div class="pl-word"><span>M</span><span>S</span><span>G</span></div>
      <div class="pl-sub">Multiservicio del Golfo CME</div>
    </div>
    <div class="pl-bottom">
      <div class="pl-bar"><i></i></div>
      <div class="pl-count"><span>000</span><small>%</small></div>
    </div>
  </div>
</div>
<div class="cursor"></div><div class="cursor-ring"><span>Ver</span></div>
<div class="progress"></div>
'''


def header(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''<header class="header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="MSG — Inicio"><img src="/assets/logos/msg-white.png" alt="MSG Multiservicio del Golfo CME" width="744" height="284"></a>
    <nav class="nav" aria-label="Principal">
      {a('/', 'Inicio', 'home')}
      {a('/servicios', 'Servicios', 'serv')}
      {a('/contacto', 'Contacto', 'cont')}
    </nav>
    <div class="h-actions">
      <span class="tagpill h-iso">ISO 9001:2015</span>
      <a class="btn btn-light magnetic" href="/contacto">Solicita tu cotización ahora {ARR}</a>
      <button class="menu-btn magnetic" data-menu aria-controls="oc" aria-expanded="false">Menú <span class="burger"><i></i><i></i></span></button>
    </div>
  </div>
</header>
''' + offcanvas(active) + dock()


def offcanvas(active):
    links = [('/', 'Inicio', 'home', 0), ('/servicios', 'Servicios', 'serv', 1),
             ('/contacto', 'Contacto', 'cont', 2), ('/assets/docs/brochure-msg.pdf', 'Brochure', 'pdf', 3)]
    imgs = [('construccion.webp', 'Construcción y suministro'), ('gas-fuego.webp', 'Sistemas de gas y fuego'),
            ('contraincendio.webp', 'Atención personalizada'), ('montacargas.webp', 'Descarga nuestro brochure')]
    cur_idx = {'home': 0, 'serv': 1, 'cont': 2}.get(active, 0)
    lk = ''
    for i, (href, label, key, idx) in enumerate(links):
        tgt = ' target="_blank" rel="noopener"' if key == 'pdf' else ''
        cur = ' is-current' if key == active else ''
        lk += f'''
        <a class="oc-link{cur}" href="{href}"{tgt} data-img="{idx}">
          <span class="num oc-fade">{i + 1:02d}</span>
          <span class="mask"><span class="t"><span class="roll"><span class="roll-in"><span>{label}</span><span><span class="ol-s">{label}</span></span></span></span></span></span>
          <span class="go oc-fade">{ARR2}</span><span class="line"></span>
        </a>'''
    media = ''.join(f'<img src="/assets/img/{f}" alt="" data-cap="{c}"{" class=\"is-on\"" if i == cur_idx else ""} loading="lazy">' for i, (f, c) in enumerate(imgs))
    chips = ''.join(f'<a href="/servicios#{k}">{t}</a>' for k, t, *_ in SERVICES)
    return f'''<div class="oc" id="oc" role="dialog" aria-modal="true" aria-label="Menú" aria-hidden="true">
  <div class="oc-bg"><span></span><span></span><span></span><span></span></div>
  <img class="oc-big" src="{GEAR}" alt="">
  <div class="oc-scroll" data-lenis-prevent>
    <span class="oc-grip"></span>
    <div class="wrap">
      <div class="oc-top">
        <a class="brand" href="/"><img src="/assets/logos/msg-white.png" alt="MSG"></a>
        <button class="oc-close" data-menu-close>Cerrar <span class="x">{XI}</span></button>
      </div>
      <div class="oc-main">
        <nav class="oc-nav" aria-label="Menú principal">{lk}
        </nav>
        <div class="oc-aside">
          <div class="oc-media oc-fade">{media}<span class="cap">{imgs[cur_idx][1]}</span></div>
          <div class="oc-quick oc-fade">
            <a href="tel:{PHONE1}">{PHONE} Llamar</a>
            <a href="mailto:{EMAIL}">{MAIL} Correo</a>
          </div>
          <div class="oc-fade"><p class="oc-h">Servicios</p><div class="oc-services">{chips}</div></div>
        </div>
      </div>
      <div class="oc-foot oc-fade">
        <span>Llámanos: <a href="tel:{PHONE1}">{PHONE1}</a> / <a href="tel:{PHONE2}">{PHONE2}</a></span>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <span>ISO 9001:2015 · NMX-CC-9001-IMNC-2015</span>
      </div>
    </div>
  </div>
</div>
'''


def dock():
    return f'''<nav class="dock" aria-label="Acciones rápidas">
  <a class="dock-btn" href="tel:{PHONE1}">{PHONE}<span>Llamar</span></a>
  <a class="dock-cta" href="/contacto">Cotizar ahora {ARR2}</a>
  <button class="dock-btn" data-menu aria-controls="oc" aria-expanded="false"><span class="burger"><i></i><i></i></span><span>Menú</span></button>
</nav>
'''


FOOTER = f'''<footer class="footer on-dark">
  <div class="wrap">
    <div class="footer-top">
      <div class="f-brand">
        <img src="/assets/logos/msg-white.png" alt="MSG Multiservicio del Golfo CME" width="744" height="284">
        <h4>Multiservicio del Golfo CME</h4>
        <p>“Tu mejor aliado comercial en sistemas contra incendios, soluciones industriales y mantenimiento especializado.”</p>
      </div>
      <div>
        <h4>Navegación</h4>
        <ul>
          <li><a href="/">Inicio</a></li>
          <li><a href="/servicios">Servicios</a></li>
          <li><a href="/contacto">Contacto</a></li>
        </ul>
      </div>
      <div>
        <h4>Contáctanos</h4>
        <ul>
          <li><a href="tel:{PHONE1}">Llámanos: {PHONE1}</a></li>
          <li><a href="tel:{PHONE2}">{PHONE2}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
      </div>
      <button class="to-top magnetic" data-top aria-label="Volver arriba">{UP}</button>
    </div>
    <p class="big" aria-hidden="true">{ol('MSG', fill='end')}</p>
  </div>
  <div class="footer-bottom">
    <div class="wrap">
      <span>© <span data-year>2026</span> Multiservicio del Golfo CME</span>
      <span>Desarrollo 2025 — <a href="https://partumdesign.com.mx" target="_blank" rel="noopener">Partum Design Agency</a></span>
    </div>
  </div>
</footer>
<script src="/assets/vendor/gsap.min.js" defer></script>
<script src="/assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="/assets/vendor/lenis.min.js" defer></script>
<script src="/assets/js/main.js" defer></script>
<script>
  setTimeout(function () {{
    if (!window.__msgReady) {{
      var p = document.getElementById('preloader'); if (p) p.remove();
      document.documentElement.className = 'no-js';
    }}
  }}, 6000);
</script>
</body>
</html>
'''


def cta(label):
    return f'''<section class="cta-band on-dark">
  <img class="gear" src="{GEAR}" alt="">
  <div class="wrap">
    <h2 class="display h-lg" data-split>Contáctenos para brindarle una atención personalizada</h2>
    <a class="cta-circle magnetic" href="/contacto">{label}{ARR2}</a>
  </div>
</section>
'''


# ---------------------------------------------------------------- INICIO
gear_img = f'<img src="{GEAR}" alt="">'
tick = ''
for i, (k, t, *_) in enumerate(SERVICES):
    txt = ol(t, 'thin fill-white') if i % 2 else t
    tick += f'<span class="ticker-item">{txt}{gear_img}</span>'
rot = ''.join(f'<span>{w}</span>' for w in ['Gas y fuego', 'Detección y alarma', 'Supresión de fuego', 'Contraincendio', 'Transporte'])

hs_cards = ''.join(f'''
          <a class="hs-card" href="/servicios#{k}" data-cursor="Ver">
            <img src="/assets/img/{img}" alt="{t}" loading="lazy">
            <div class="top"><span class="n">{ol(f"{i + 1:02d}", "thin fill-white")}</span><span class="go">{ARR2}</span></div>
            <div><h3 class="display">{t}</h3><p>{short}</p></div>
          </a>''' for i, (k, t, img, short, _) in enumerate(SERVICES))
hs_cards += f'''
          <a class="hs-card end" href="/servicios" data-cursor="Ir">
            <img class="gear" src="{GEAR}" alt="">
            <span class="mono">MSG — Soluciones</span>
            <div><div class="big">Ver todos los servicios</div><span class="btn btn-light" style="margin-top:28px">Servicios {ARR}</span></div>
          </a>'''

band1 = ''
band2 = ''
for _ in range(2):
    band1 += f'<span>Sistemas contraincendio</span><img class="sep" src="{GEAR}" alt="">{ol("Gas y fuego", "fill-white")}<img class="sep" src="{GEAR}" alt=""><span>Detección y alarma</span><img class="sep" src="{GEAR}" alt="">{ol("Supresión", "fill-white")}<img class="sep" src="{GEAR}" alt="">'
    band2 += f'{ol("Transporte", "fill-white")}<img class="sep" src="{GEAR}" alt=""><span>Mantenimiento</span><img class="sep" src="{GEAR}" alt="">{ol("Construcción", "fill-white")}<img class="sep" src="{GEAR}" alt=""><span>Consultoría</span><img class="sep" src="{GEAR}" alt="">'

caps = [('Servicios de mantenimiento', 'contraincendio.webp'), ('Construcción', 'construccion.webp'),
        ('Consultoría', 'p-ingenieria.webp'), ('Suministros de equipo', 'almacen-2.webp'), ('Soluciones', 'supresion.webp')]
caplist = ''.join(f'<li class="reveal" data-img="/assets/img/{im}"><span class="n">{i + 1:02d}</span><span class="t">{c}</span><span class="i">{ARR2}</span></li>' for i, (c, im) in enumerate(caps))
clients = [('pemex', 'PEMEX'), ('cmi', 'Construcción y Mantenimientos Integrales S.A. de C.V.'), ('nglobal', 'NGLOBAL'),
           ('cliente-oc', 'Cliente MSG'), ('gree', 'GREE'), ('cliente-m', 'Cliente MSG')]
cl = ''.join(f'<div class="client"><img src="/assets/logos/{f}.png" alt="{a}" loading="lazy"></div>' for f, a in clients)

home = head('MSG — Multiservicio del Golfo CME', 'Tu mejor aliado comercial en sistemas contra incendios, soluciones industriales y mantenimiento especializado.') + header('home') + f'''
<main id="main">
<section class="hero on-dark" id="top">
  <div class="hero-media">
    <video autoplay muted loop playsinline preload="auto" poster="/assets/img/hero-poster.jpg"><source src="/assets/video/hero.mp4" type="video/mp4"></video>
  </div>
  <div class="hero-shade"></div><div class="hero-grid"></div><div class="hero-spot"></div><div class="hero-noise"></div>
  <div class="wrap hero-inner">
    <div class="hero-top">
      <div class="hero-tags"><span class="tagpill"><span class="dot"></span>Ciudad del Carmen, Campeche</span><span class="tagpill">ISO 9001:2015</span></div>
      <a class="tagpill hide-m" href="tel:{PHONE1}">Llámanos: {PHONE1} / {PHONE2}</a>
    </div>
    <h1 class="hero-title">
      <span class="line"><span class="li pre">Bienvenido a</span></span>
      <span class="line"><span class="li">Multiservicio</span></span>
      <span class="line"><span class="li">{ol('del Golfo', 'fill-white')}<span class="cme">CME</span><img class="gear-i" src="{GEAR}" alt=""></span></span>
    </h1>
    <div class="hero-bottom">
      <div>
        <p class="quote">“Tu mejor aliado comercial en sistemas contra incendios, soluciones industriales y mantenimiento especializado.”</p>
        <div class="actions">
          <a class="btn btn-primary magnetic" href="/servicios">Conoce nuestros servicios {ARR}</a>
          <a class="btn btn-ghost magnetic" href="/contacto">Solicita tu cotización</a>
        </div>
      </div>
      <div class="rotator"><span class="mono">Soluciones en</span><div class="rot-box">{rot}</div></div>
    </div>
  </div>
  <div class="scroll-cue"><i></i>Scroll</div>
  <div class="ticker"><div class="ticker-track">{tick}{tick}</div></div>
</section>

<section class="statement" id="nosotros">
  <div class="wrap">
    <span class="eyebrow reveal">¿Quiénes somos?</span>
    <p class="stmt" data-scrub>En <span class="hl">MSG</span>, trabajamos con cada uno de nuestros clientes para desarrollar soluciones integrales y rentables que se adaptan a sus necesidades específicas.</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap about">
    <div class="about-copy">
      <h2 class="display h-lg" data-split>En MSG <span class="accent">(Multiservicio del Golfo CME)</span></h2>
      <p class="lead reveal">Somos una empresa dedicada a la construcción y suministro de equipos industriales, contando con un equipo de profesionales de la ingeniería y la construcción, consolidados a través de una amplia experiencia y práctica.</p>
      <div class="reveal" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:34px">
        <a class="btn btn-primary magnetic" href="/assets/docs/brochure-msg.pdf" target="_blank" rel="noopener">Descarga nuestro brochure {ARR}</a>
        <a class="btn btn-line magnetic" href="/servicios">Ver servicios</a>
      </div>
      <div class="stats reveal">
        <div class="stat"><b>+<span data-count="5">5</span></b><span>Años de experiencia</span></div>
        <div class="stat"><b><span data-count="5" data-pad="2">05</span></b><span>Líneas de servicio</span></div>
        <div class="stat"><b>ISO</b><span>9001:2015 certificado</span></div>
      </div>
    </div>
    <div class="about-media img-reveal">
      <img src="/assets/img/construccion.webp" alt="Equipo MSG en obra" loading="lazy" data-parallax>
      <div class="tag"><small>MSG / Construcción y suministro</small>Soluciones integrales y rentables para la industria</div>
    </div>
  </div>
</section>

<section class="hs on-dark" id="servicios">
  <div class="hs-pin">
    <div class="wrap hs-head">
      <div>
        <span class="eyebrow">Conoce las</span>
        <h2 class="display h-lg" data-split>Soluciones {ol('MSG', fill='1')}</h2>
      </div>
      <div class="hs-count"><b class="hs-cur">01</b><span>/ 05</span><a class="link-arrow hide-m" href="/servicios">Ver todos los servicios {ARR2}</a></div>
    </div>
    <div class="hs-viewport">
      <div class="hs-track">{hs_cards}
      </div>
    </div>
    <div class="wrap"><div class="hs-bar"><i></i></div></div>
  </div>
</section>

<section class="band" aria-hidden="true">
  <div class="band-line l1">{band1}</div>
  <div class="band-line l2">{band2}</div>
</section>

<section class="section bg-ink on-dark">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <span class="eyebrow reveal">Conoce nuestra</span>
        <h2 class="display h-lg" data-split>Misión {ol('&amp;', fill='1')} Visión</h2>
      </div>
      <span class="sec-index reveal">MSG — Propósito</span>
    </div>
    <div class="mv">
      <div class="mv-item reveal">
        <span class="big-n">{ol('01', 'fill-white', fill='1')}</span>
        <span class="mono">Misión</span>
        <p>Somos una empresa de multiservicios, comprometida con la excelencia en cada paso de nuestros proyectos. Nuestra misión es cumplir con expectativas y necesidades de nuestros clientes antes, durante y después de cada proyecto, de una manera responsable y eficaz. Nos esforzamos por ofrecer soluciones integrales y personalizadas, asegurando una experiencia positiva.</p>
      </div>
      <div class="mv-item reveal">
        <span class="big-n">{ol('02', 'fill-white', fill='1')}</span>
        <span class="mono">Visión</span>
        <p>Nuestra visión es posicionarnos como empresa líder en eficacia y calidad de mantenimientos múltiples, cumpliendo con todos y cada uno de los trabajos de manera responsable, a tiempo y en forma. Nos esforzamos por garantizar que nuestro personal esté en constante capacitación y motivación, logrando que se sientan satisfechos y orgullosos de permanecer al equipo.</p>
      </div>
    </div>
  </div>
</section>

<section class="section bg-steel">
  <div class="wrap lines">
    <div class="lines-copy">
      <span class="eyebrow reveal">Experiencia</span>
      <h2 class="display h-md" data-split style="margin-top:20px">+5 años en la industria de la construcción</h2>
      <p class="reveal">Nuestro personal cuenta con más de 5 años de experiencia en la industria de construcción, lo que nos ayuda a tener mejor visión en el desarrollo de cualquier proyecto.</p>
      <div class="callout reveal">
        <h4>Tenemos los mejores lineamientos</h4>
        <p>Tenemos el firme compromiso de implementar las soluciones apropiadas para la apertura y seguridad de las instalaciones, ya sea una escuela, hospital, centro de transporte o almacenamiento, sitio industrial o alguna sede corporativa.</p>
      </div>
    </div>
    <ul class="cap-list">{caplist}</ul>
  </div>
  <div class="hover-img"><img src="/assets/img/construccion.webp" alt=""></div>
</section>

{cta('Contacto')}

<section class="section" id="iso">
  <div class="wrap iso">
    <div>
      <span class="eyebrow reveal">Ve nuestra certificación ISO en tu idioma</span>
      <h2 class="display h-md" data-split style="margin-top:20px">Soluciones certificadas en <span class="accent">seguridad y gas</span></h2>
      <p class="lead reveal" style="margin-top:22px">Confianza, precisión y cumplimiento con estándares internacionales ISO.</p>
      <p class="reveal" style="color:var(--muted);margin:10px 0 0"><em>Certified Solutions in Safety and Gas — Trust, precision, and compliance with international ISO standards.</em></p>
      <div class="iso-badges reveal">
        <span class="chip">ISO 9001:2015</span>
        <span class="chip">NMX-CC-9001-IMNC-2015</span>
        <span class="chip">Gas · Fuego · Supresión</span>
      </div>
      <a class="btn btn-primary reveal magnetic" href="/assets/docs/certificado-iso-9001.pdf" target="_blank" rel="noopener">Descargar certificado (PDF) {ARR}</a>
    </div>
    <div class="certs">
      <a class="cert reveal tilt" href="/assets/docs/certificado-iso-9001.pdf" target="_blank" rel="noopener" data-cursor="PDF">
        <img src="/assets/img/cert-es.webp" alt="Certificado ISO 9001:2015 en español" loading="lazy">
        <div class="cert-meta"><div><b>Soluciones Certificadas en Seguridad y Gas</b><small>Confianza, precisión y cumplimiento con estándares internacionales ISO.</small></div><span class="lang">ES</span></div>
      </a>
      <a class="cert reveal tilt" href="/assets/docs/certificado-iso-9001.pdf" target="_blank" rel="noopener" data-cursor="PDF">
        <img src="/assets/img/cert-en.webp" alt="ISO 9001:2015 certificate in English" loading="lazy">
        <div class="cert-meta"><div><b>Certified Solutions in Safety and Gas</b><small>Trust, precision, and compliance with international ISO standards.</small></div><span class="lang">EN</span></div>
      </a>
    </div>
  </div>
</section>

<section class="section tight bg-steel" id="clientes">
  <div class="wrap">
    <div class="sec-head" style="margin-bottom:40px">
      <div><span class="eyebrow reveal">Confían en nosotros</span><h2 class="display h-md" data-split style="margin-top:18px">Nuestros clientes</h2></div>
    </div>
  </div>
  <div class="clients"><div class="marquee">{cl}{cl}{cl}</div></div>
</section>
</main>
''' + FOOTER

# ---------------------------------------------------------------- SERVICIOS
steps = ['Definición de proyecto', 'Diseño de ingeniería', 'ADM. de proyecto', 'Ejecución y comisaría', 'Mantenimiento y servicio']
st = ''.join(f'<div class="step"><span class="bar"></span><span class="mono">Fase {i + 1:02d}</span><h3>{s}</h3></div>' for i, s in enumerate(steps))
rent = [('montacargas.webp', 'Montacargas'), ('almacenamiento.webp', 'Almacenamiento'), ('grua-60.webp', 'Grúas 60 tons'), ('hiab.webp', 'Hiabs hasta 200 tons')]
rc = ''.join(f'<a class="rent-card reveal tilt" href="/contacto" data-cursor="Cotizar"><div class="img"><img src="/assets/img/{f}" alt="{t}" loading="lazy"></div><div class="body"><div><span class="mono">R-{i + 1:02d}</span><h3>{t}</h3></div><span class="arrow">{ARR2}</span></div></a>' for i, (f, t) in enumerate(rent))
rows = ''
for i, (k, t, img, short, ps) in enumerate(SERVICES):
    body = ''.join(f'<p>{p}</p>' for p in ps)
    rows += f'''
      <article class="svc-row" id="{k}">
        <span class="n">{ol(f"{i + 1:02d}", "thin", fill="1")}</span>
        <div>
          <h3 class="display h-md" data-split>{t}</h3>
          <div class="q reveal">¿En qué consiste este servicio?</div>
          <div class="reveal">{body}</div>
          <a class="btn btn-primary magnetic reveal" href="/contacto">Cotizar {ARR}</a>
        </div>
        <div class="media img-reveal"><img src="/assets/img/{img}" alt="{t}" loading="lazy" data-parallax></div>
      </article>'''
projects = [
    ('adiestramiento', 'Adiestramiento', 'Adiestramiento', 'p-adiestramiento.webp', 'Curso de Capacitación', 'Servi Sistemas de Energía S.A. de C.V.', '2024'),
    ('suministro', 'Suministro para equipos', 'Suministro para equipos', 'p-suministro.webp', 'Suministro de equipos para Instalaciones Marinas AA', 'Construcción y Mantenimiento Integrales S.A. de C.V.', '2024'),
    ('ingenieria', 'Ingeniería de sistemas', 'Ingeniería de detalle en sistema de detección y alarma de motogenerador', 'p-ingenieria.webp', 'Ingeniería de Detalle en Sistema', 'PEMEX', '2024'),
    ('instalacion', 'Instalación de sistemas', 'Instalación en sistema de detección y alarma de motogenerador', 'p-instalacion.webp', 'Detección de Alarmas', 'PEMEX', '2024'),
    ('graficos', 'Generación de gráficos', 'Generación de gráficos dinámicos', 'p-graficos-1.webp', 'Suministro, Instalación y Puesta en marcha para el sistema de gas y fuego', 'OMEGAS SERVICES', '2025'),
    ('graficos', 'Generación de gráficos', 'Generación de gráficos dinámicos', 'p-graficos-2.webp', 'Generación de Gráficos dinámicos de estación de gas', 'MARSORI INTERNATIONAL DE NEGOCIOS SA DE CV', '2025'),
]
tabs = '<button class="tab active" data-filter="all">Todos</button>' + ''.join(
    f'<button class="tab" data-filter="{k}">{l}</button>' for k, l in [('adiestramiento', 'Adiestramiento'), ('suministro', 'Suministro para equipos'), ('ingenieria', 'Ingeniería de sistemas'), ('instalacion', 'Instalación de sistemas'), ('graficos', 'Generación de gráficos')])
pj = ''.join(f'''
      <article class="project" data-cat="{c}">
        <div class="img"><img src="/assets/img/{img}" alt="{h}" loading="lazy"></div>
        <div class="body">
          <span class="cat">{i + 1:02d} — {cl_}</span>
          <h3>{h}</h3>
          <dl><dt>Descripción</dt><dd>{d}</dd><dt>Cliente</dt><dd>{cli}</dd><dt>Año</dt><dd>{y}</dd></dl>
        </div>
      </article>''' for i, (c, cl_, h, img, d, cli, y) in enumerate(projects))


def letters(word):
    return ''.join(f'<span class="ch">{ch}</span>' for ch in word)


serv = head('Servicios — MSG Multiservicio del Golfo CME', 'MSG ofrece una amplia gama de soluciones: sistemas de gas y fuego, detección y alarma, supresión de fuego, sistemas contraincendio, transporte y renta de maquinaria pesada.') + header('serv') + f'''
<main id="main">
<section class="page-hero on-dark">
  <div class="bg"><img src="/assets/img/pci.webp" alt=""></div>
  <div class="wrap">
    <div class="crumbs ph-in"><a href="/">Inicio</a><span>/</span><span>Servicios</span></div>
    <h1 class="page-title" aria-label="Servicios">{letters('Servicios')}</h1>
    <div class="ph-row">
      <span class="eyebrow ph-in">“Tu mejor aliado comercial”</span>
      <div class="ph-in">
        <p class="lead">MSG ofrece una amplia gama de soluciones para resolver las necesidades de cualquier sector o industria del mercado, ya sea en el interior o exterior de cualquier edificio, escuela, hospital, centro de transporte o almacenamiento, sitio industrial o alguna sede corporativa.</p>
        <a class="btn btn-light magnetic" href="#trabajos" style="margin-top:20px">Ver nuestros trabajos {ARR}</a>
      </div>
    </div>
    <div class="process">{st}</div>
  </div>
</section>

<section class="section" id="lista">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow reveal">Servicios</span><h2 class="display h-lg" data-split>Lo que {ol('hacemos', fill='1')}</h2></div>
      <span class="sec-index reveal">05 líneas de servicio</span>
    </div>
    <div class="svc-rows">{rows}
    </div>
  </div>
</section>

<section class="band" aria-hidden="true">
  <div class="band-line l1">{band1}</div>
  <div class="band-line l2">{band2}</div>
</section>

<section class="section bg-steel" id="renta">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow reveal">Renta de maquinaria</span><h2 class="display h-lg" data-split>Renta de maquinaria pesada <span class="accent">para construcción</span></h2></div>
      <a class="btn btn-primary reveal magnetic" href="/contacto">Obtén tu cotización {ARR}</a>
    </div>
    <div class="rent">{rc}</div>
  </div>
</section>

<section class="section bg-ink on-dark" id="trabajos">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow reveal">Portafolio</span><h2 class="display h-lg" data-split>Trabajos {ol('realizados', fill='1')}</h2></div>
      <span class="sec-index reveal">2024 — 2025</span>
    </div>
    <div class="tabs reveal">{tabs}</div>
    <div class="projects" data-swipe>{pj}
    </div>
    <div class="swipe-hint"><span>Desliza</span><i><b></b></i><span class="sw-count">1 / 6</span></div>
  </div>
</section>

{cta('Cotizar')}
</main>
''' + FOOTER

# ---------------------------------------------------------------- CONTACTO
cont = head('Contacto — MSG Multiservicio del Golfo CME', 'Mándanos un mensaje y hablemos de la seguridad de tu empresa.') + header('cont') + f'''
<main id="main">
<section class="page-hero on-dark">
  <div class="bg"><img src="/assets/img/gas-fuego.webp" alt=""></div>
  <div class="wrap">
    <div class="crumbs ph-in"><a href="/">Inicio</a><span>/</span><span>Contacto</span></div>
    <h1 class="page-title sm" aria-label="Contáctanos">{letters('Contáctanos')}</h1>
    <div class="ph-row">
      <span class="eyebrow ph-in">Contacto directo</span>
      <p class="lead ph-in">Mándanos un mensaje y hablemos de la seguridad de tu empresa.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap contact">
    <div>
      <span class="eyebrow reveal">Datos de contacto</span>
      <h2 class="display h-md" data-split style="margin-top:20px">Hablemos de tu {ol('proyecto', 'thin', fill='1')}</h2>
      <div class="quick">
        <a href="tel:9381197097">{PHONE}Llamar</a>
        <a href="mailto:{EMAIL}">{MAIL}Correo</a>
        <a href="{MAPS}" target="_blank" rel="noopener">{PIN}Cómo llegar</a>
      </div>
      <div class="c-list">
        <a class="c-item reveal" href="{MAPS}" target="_blank" rel="noopener"><span class="ic">{PIN}</span><div><span class="mono">Dirección</span><p>{ADDRESS}</p></div></a>
        <div class="c-item reveal"><span class="ic">{PHONE}</span><div><span class="mono">Teléfono</span><a href="tel:9381197097">93 8119 7097</a><a href="tel:{PHONE1}" style="font-size:15px;font-weight:500;color:var(--muted)">{PHONE1} / {PHONE2}</a></div></div>
        <div class="c-item reveal"><span class="ic">{MAIL}</span><div><span class="mono">Correo</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
      </div>
    </div>
    <form class="form reveal" id="contact-form">
      <span class="eyebrow">Formulario</span>
      <h2 class="display h-sm">Envíanos un mensaje</h2>
      <div class="form-row">
        <div class="field"><input id="nombre" name="nombre" required autocomplete="name" placeholder=" "><label for="nombre">Nombre</label></div>
        <div class="field"><input id="email" name="email" type="email" required autocomplete="email" inputmode="email" placeholder=" "><label for="email">Email</label></div>
      </div>
      <div class="field"><textarea id="mensaje" name="mensaje" required placeholder=" "></textarea><label for="mensaje">Mensaje</label></div>
      <button class="btn btn-primary magnetic" type="submit">Enviar {ARR}</button>
      <p class="note">Al enviar se abrirá tu aplicación de correo con el mensaje dirigido a {EMAIL}.</p>
    </form>
  </div>
</section>
<div class="map"><iframe title="Ubicación MSG" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Calle+San+Gabriel+Norte+Residencial+San+Miguel+24157+Ciudad+del+Carmen+Campeche&amp;output=embed"></iframe></div>
</main>
''' + FOOTER

for name, html in [('index.html', home), ('servicios.html', serv), ('contacto.html', cont)]:
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as fh:
        fh.write(html)
print('ok')
