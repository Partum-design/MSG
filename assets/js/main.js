/* MSG — interacción y animación (GSAP + ScrollTrigger + Lenis) */
(() => {
  const d = document;
  const html = d.documentElement;
  const $ = (s, c = d) => c.querySelector(s);
  const $$ = (s, c = d) => Array.from(c.querySelectorAll(s));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(pointer: fine)').matches;
  const isMobile = () => innerWidth <= 860;
  const G = window.gsap;
  const ST = window.ScrollTrigger;
  const pre = $('#preloader');

  if (!G || !ST) { pre && pre.remove(); html.className = 'no-js'; return; }
  G.registerPlugin(ST);
  window.__msgReady = true;

  /* ---------------- scroll suave ---------------- */
  let lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new window.Lenis({ lerp: 0.1, smoothWheel: true });
    lenis.on('scroll', ST.update);
    G.ticker.add((t) => lenis.raf(t * 1000));
    G.ticker.lagSmoothing(0);
    lenis.stop();
  }
  const goTo = (target, offset = 0) => {
    if (lenis) lenis.scrollTo(target, { offset, duration: 1.4 });
    else if (typeof target === 'number') scrollTo({ top: target, behavior: 'smooth' });
    else target.scrollIntoView({ behavior: 'smooth' });
  };

  /* ---------------- utilidades de texto ---------------- */
  const wrapWord = (node) => {
    const w = d.createElement('span'); w.className = 'w';
    const i = d.createElement('span'); i.className = 'wi';
    node.replaceWith(w); i.appendChild(node); w.appendChild(i);
  };
  function splitWords(el) {
    const walk = (node) => {
      Array.from(node.childNodes).forEach((n) => {
        if (n.nodeType === 3) {
          const frag = d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((p) => {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(d.createTextNode(' ')); return; }
            const w = d.createElement('span'); w.className = 'w';
            const i = d.createElement('span'); i.className = 'wi'; i.textContent = p;
            w.appendChild(i); frag.appendChild(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) {
          if (n.classList.contains('ol') || n.tagName === 'IMG') wrapWord(n);
          else walk(n);
        }
      });
    };
    walk(el);
    return $$('.wi', el);
  }
  function splitPlain(el) {
    const walk = (node) => {
      Array.from(node.childNodes).forEach((n) => {
        if (n.nodeType === 3) {
          const frag = d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((p) => {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(d.createTextNode(' ')); return; }
            const s = d.createElement('span'); s.className = 'sw'; s.textContent = p; frag.appendChild(s);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    walk(el);
    return $$('.sw', el);
  }

  /* ---------------- preloader ---------------- */
  const quick = html.classList.contains('pl-quick') || reduce;
  const panels = pre ? $$('.pl-panels span', pre) : [];
  try { sessionStorage.setItem('msg-v', '1'); } catch (e) { /* privado */ }

  const loaded = new Promise((res) => {
    if (d.readyState === 'complete') res();
    else addEventListener('load', res, { once: true });
    setTimeout(res, quick ? 900 : 3200);
  });

  function exitPreloader() {
    initScroll();
    const tl = G.timeline({
      onComplete: () => { pre && pre.classList.remove('is-active'); lenis && lenis.start(); ST.refresh(); }
    });
    if (!quick) tl.to('.pl-inner > *', { y: -40, opacity: 0, duration: 0.6, ease: 'power3.in', stagger: 0.06 });
    tl.to(panels, { yPercent: -100, duration: 1.1, ease: 'expo.inOut', stagger: 0.07 }, quick ? 0.05 : '-=0.25');
    tl.add(intro(), '-=0.8');
  }

  if (!pre) { initScroll(); intro(); lenis && lenis.start(); }
  else if (quick) { loaded.then(exitPreloader); }
  else {
    const count = $('.pl-count span', pre);
    const bar = $('.pl-bar i', pre);
    const o = { v: 0 };
    G.from('.pl-word span', { yPercent: 110, duration: 1, ease: 'expo.out', stagger: 0.08, delay: 0.1 });
    G.from('.pl-gear, .pl-sub, .pl-top', { opacity: 0, y: 14, duration: 0.8, ease: 'power3.out', stagger: 0.08, delay: 0.2 });
    const counting = G.to(o, {
      v: 100, duration: 1.8, ease: 'power2.inOut',
      onUpdate: () => { count.textContent = String(Math.round(o.v)).padStart(3, '0'); bar.style.transform = `scaleX(${o.v / 100})`; }
    });
    Promise.all([counting.then(), loaded]).then(exitPreloader);
  }

  /* volver con el botón atrás (bfcache) */
  addEventListener('pageshow', (e) => {
    if (e.persisted && pre) { G.set(panels, { yPercent: -100 }); pre.classList.remove('is-active'); lenis && lenis.start(); }
  });

  /* ---------------- intro por página ---------------- */
  function intro() {
    const tl = G.timeline({ defaults: { ease: 'expo.out' } });
    tl.from('.header .wrap', { yPercent: -100, opacity: 0, duration: 1.2 }, 0.2);
    if ($('.hero')) {
      tl.from('.hero-media', { scale: 1.3, duration: 2.4, ease: 'power3.out' }, 0)
        .from('.hero-title .li', { yPercent: 120, rotate: 2, duration: 1.5, stagger: 0.12 }, 0.1)
        .fromTo('.hero-title .ol-f', { clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', duration: 0.9, ease: 'power3.inOut' }, 0.9)
        .to('.hero-title .ol-f', { clipPath: 'inset(0 0 0 100%)', duration: 0.9, ease: 'power3.inOut' }, 1.85)
        .from('.hero-title .gear-i', { scale: 0, rotate: -180, duration: 1.4 }, 0.8)
        .from('.hero-top > *, .hero .quote, .hero .actions > *, .rotator, .scroll-cue', { y: 30, opacity: 0, duration: 1.2, stagger: 0.07 }, 0.6)
        .from('.ticker', { yPercent: 100, duration: 1.3 }, 0.7);
    }
    if ($('.page-hero')) {
      tl.from('.page-hero .bg img', { scale: 1.35, duration: 2.2, ease: 'power3.out' }, 0)
        .from('.page-title .ch', { yPercent: 115, duration: 1.3, stagger: 0.045 }, 0.1)
        .from('.ph-in', { y: 30, opacity: 0, duration: 1.1, stagger: 0.08 }, 0.5)
        .from('.process .step', { y: 30, opacity: 0, duration: 1, stagger: 0.07 }, 0.7)
        .from('.process .bar', { scaleX: 0, duration: 1.2, stagger: 0.1 }, 0.9);
    }
    return tl;
  }

  /* ---------------- header + progreso ---------------- */
  const header = $('.header');
  const progress = $('.progress');
  let menuOpen = false;
  ST.create({
    start: 0, end: 'max',
    onUpdate: (s) => {
      const y = s.scroll();
      header.classList.toggle('is-solid', y > 40);
      if (!menuOpen) header.classList.toggle('is-hidden', s.direction === 1 && y > 320);
      progress.style.transform = `scaleX(${s.progress})`;
    }
  });

  /* ---------------- menú off-canvas ---------------- */
  const oc = $('#oc');
  const dock = $('.dock');
  const ocTl = G.timeline({ paused: true, defaults: { ease: 'expo.inOut' } })
    .fromTo('.oc-bg span', { scaleY: 0 }, { scaleY: 1, duration: 0.9, stagger: 0.07 })
    .fromTo('.oc-link .t', { yPercent: 115 }, { yPercent: 0, duration: 1.1, ease: 'expo.out', stagger: 0.07 }, '-=0.35')
    .fromTo('.oc-top, .oc-fade', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.9, ease: 'power3.out', stagger: 0.035 }, '-=0.95')
    .fromTo('.oc-big', { opacity: 0, rotate: -120, scale: 0.6 }, { opacity: 0.05, rotate: 0, scale: 1, duration: 1.6, ease: 'expo.out' }, 0.4);

  function openMenu() {
    if (menuOpen) return;
    menuOpen = true;
    oc.classList.add('is-open'); oc.setAttribute('aria-hidden', 'false');
    $$('[data-menu]').forEach((b) => b.setAttribute('aria-expanded', 'true'));
    dock && dock.classList.add('menu-open');
    header.classList.remove('is-hidden');
    lenis ? lenis.stop() : d.body.classList.add('is-locked');
    $('.oc-scroll').scrollTop = 0;
    navigator.vibrate && navigator.vibrate(8);
    ocTl.timeScale(1).play();
  }
  function closeMenu() {
    if (!menuOpen) return;
    menuOpen = false;
    $$('[data-menu]').forEach((b) => b.setAttribute('aria-expanded', 'false'));
    dock && dock.classList.remove('menu-open');
    ocTl.eventCallback('onReverseComplete', () => {
      oc.classList.remove('is-open'); oc.setAttribute('aria-hidden', 'true');
      lenis ? lenis.start() : d.body.classList.remove('is-locked');
    });
    ocTl.timeScale(1.7).reverse();
  }
  $$('[data-menu]').forEach((b) => b.addEventListener('click', () => (menuOpen ? closeMenu() : openMenu())));
  $$('[data-menu-close]').forEach((b) => b.addEventListener('click', closeMenu));
  addEventListener('keydown', (e) => { if (e.key === 'Escape') closeMenu(); });

  // imagen de vista previa por link
  const ocImgs = $$('.oc-media img');
  const ocCap = $('.oc-media .cap');
  $$('.oc-link').forEach((a) => a.addEventListener('mouseenter', () => {
    const i = +a.dataset.img;
    ocImgs.forEach((im, j) => im.classList.toggle('is-on', j === i));
    if (ocCap && ocImgs[i]) ocCap.textContent = ocImgs[i].dataset.cap;
  }));

  // deslizar hacia abajo para cerrar (móvil)
  const ocScroll = $('.oc-scroll');
  let ty = 0, tTop = 0;
  ocScroll.addEventListener('touchstart', (e) => { ty = e.touches[0].clientY; tTop = ocScroll.scrollTop; }, { passive: true });
  ocScroll.addEventListener('touchend', (e) => {
    const dy = e.changedTouches[0].clientY - ty;
    if (tTop <= 0 && dy > 110) closeMenu();
  }, { passive: true });

  /* ---------------- transiciones entre páginas ---------------- */
  function leave(href) {
    if (!pre) { location.href = href; return; }
    pre.classList.add('is-active');
    const inner = $('.pl-inner', pre); if (inner) inner.style.display = 'none';
    G.fromTo(panels, { yPercent: 100 }, {
      yPercent: 0, duration: 0.75, ease: 'expo.inOut', stagger: 0.05,
      onComplete: () => { location.href = href; }
    });
  }
  d.addEventListener('click', (e) => {
    const a = e.target.closest('a');
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const href = a.getAttribute('href') || '';
    if (a.target === '_blank' || a.hasAttribute('download') || /^(tel:|mailto:)/.test(href)) return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin || /\.(pdf|mp4|jpe?g|png|webp)$/i.test(url.pathname)) return;
    const clean = (p) => p.replace(/\/index(\.html)?$/, '/').replace(/\.html$/, '').replace(/\/$/, '') || '/';
    if (clean(url.pathname) === clean(location.pathname)) {
      e.preventDefault();
      const t = url.hash && $(url.hash);
      const wasOpen = menuOpen;
      closeMenu();
      setTimeout(() => (t ? goTo(t, -10) : goTo(0)), wasOpen ? 650 : 0);
      return;
    }
    e.preventDefault();
    leave(url.href);
  });

  /* ---------------- hero: spotlight, rotador, parallax ---------------- */
  const hero = $('.hero');
  if (hero) {
    const v = $('video', hero); v && v.play && v.play().catch(() => {});
    if (fine && !reduce) {
      const title = $('.hero-title');
      const tx = G.quickTo(title, 'x', { duration: 1.2, ease: 'power3.out' });
      const tyq = G.quickTo(title, 'y', { duration: 1.2, ease: 'power3.out' });
      hero.addEventListener('mousemove', (e) => {
        const r = hero.getBoundingClientRect();
        hero.style.setProperty('--mx', `${e.clientX - r.left}px`);
        hero.style.setProperty('--my', `${e.clientY - r.top}px`);
        tx((e.clientX / r.width - 0.5) * -24);
        tyq((e.clientY / r.height - 0.5) * -12);
      });
    }
    const words = $$('.rot-box span');
    if (words.length > 1 && !reduce) {
      // línea de tiempo en bucle: se pausa con el navegador y nunca encima palabras
      G.set(words, { yPercent: 110, y: 0, visibility: 'visible' });
      G.set(words[0], { yPercent: 0 });
      const rot = G.timeline({ repeat: -1, defaults: { duration: 0.8, ease: 'expo.inOut' } });
      words.forEach((w, i) => {
        const nxt = words[(i + 1) % words.length];
        rot.to(w, { yPercent: -110 }, `+=1.6`)
          .fromTo(nxt, { yPercent: 110 }, { yPercent: 0, immediateRender: false }, '<');
      });
    }
  }

  /* ---------------- animaciones de scroll ---------------- */
  function initScroll() {
    if (reduce) { counters(true); return; }

    // hero: el video se recorta en tarjeta y el título se abre
    if (hero) {
      const tl = G.timeline({ scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
      tl.fromTo('.hero-media', { clipPath: 'inset(0% 0% 0% 0% round 0px)' }, { clipPath: 'inset(6% 4% 10% 4% round 28px)', ease: 'none' }, 0)
        .to('.hero-media video', { scale: 1.15, yPercent: 8, ease: 'none' }, 0)
        .to('.hero-title .line:nth-child(2) .li', { xPercent: -8, ease: 'none' }, 0)
        .to('.hero-title .line:nth-child(3) .li', { xPercent: 10, ease: 'none' }, 0)
        .to('.hero-inner', { yPercent: -10, opacity: 0.15, ease: 'none' }, 0)
        .to('.ticker', { yPercent: 100, ease: 'none' }, 0);
    }
    if ($('.page-hero')) {
      G.to('.page-hero .bg img', { yPercent: 12, ease: 'none', scrollTrigger: { trigger: '.page-hero', start: 'top top', end: 'bottom top', scrub: true } });
      G.to('.page-title', { xPercent: -6, ease: 'none', scrollTrigger: { trigger: '.page-hero', start: 'top top', end: 'bottom top', scrub: true } });
    }

    // titulares palabra por palabra
    $$('[data-split]').forEach((el) => {
      const wis = splitWords(el);
      G.from(wis, { yPercent: 115, duration: 1.2, ease: 'expo.out', stagger: 0.05, scrollTrigger: { trigger: el, start: 'top 88%' } });
    });

    // outline que se rellena con el scroll
    $$('.ol[data-fill]').forEach((el) => {
      const f = $('.ol-f', el);
      const end = el.dataset.fill === 'end';
      G.fromTo(f, { clipPath: 'inset(0 100% 0 0)' }, {
        clipPath: 'inset(0 0% 0 0)', ease: 'none',
        scrollTrigger: { trigger: el, start: end ? 'top bottom' : 'top 85%', end: end ? 'bottom bottom' : 'top 40%', scrub: true }
      });
    });

    // frase que se ilumina palabra por palabra
    $$('[data-scrub]').forEach((el) => {
      const sw = splitPlain(el);
      G.to(sw, { opacity: 1, stagger: 0.1, ease: 'none', scrollTrigger: { trigger: el, start: 'top 80%', end: 'bottom 45%', scrub: true } });
    });

    // reveals genéricos
    ST.batch('.reveal', {
      start: 'top 90%',
      onEnter: (b) => G.to(b, { opacity: 1, y: 0, duration: 1.1, ease: 'expo.out', stagger: 0.08, overwrite: true })
    });

    // imágenes con cortina
    $$('.img-reveal').forEach((el) => {
      G.fromTo(el, { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.5, ease: 'expo.inOut', scrollTrigger: { trigger: el, start: 'top 85%' } });
    });
    $$('[data-parallax]').forEach((img) => {
      G.fromTo(img, { yPercent: -15 }, { yPercent: 0, ease: 'none', scrollTrigger: { trigger: img.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
    });

    // banda gigante en sentidos opuestos
    $$('.band').forEach((b) => {
      G.fromTo($('.l1', b), { xPercent: 0 }, { xPercent: -30, ease: 'none', scrollTrigger: { trigger: b, start: 'top bottom', end: 'bottom top', scrub: true } });
      G.fromTo($('.l2', b), { xPercent: -30 }, { xPercent: 0, ease: 'none', scrollTrigger: { trigger: b, start: 'top bottom', end: 'bottom top', scrub: true } });
    });

    // engrane del CTA gira con el scroll
    $$('.cta-band').forEach((c) => {
      G.to($('.gear', c), { rotate: 240, ease: 'none', scrollTrigger: { trigger: c, start: 'top bottom', end: 'bottom top', scrub: true } });
    });

    // servicios horizontales (escritorio) / swipe (móvil)
    const hs = $('.hs');
    if (hs) {
      const track = $('.hs-track', hs);
      const bar = $('.hs-bar i', hs);
      const cur = $('.hs-cur', hs);
      const cards = $$('.hs-card', hs);
      const total = cards.length - 1;
      const setCount = (p) => { cur.textContent = String(Math.min(total, Math.floor(p * total) + 1)).padStart(2, '0'); bar.style.transform = `scaleX(${p})`; };
      const mm = G.matchMedia();
      mm.add('(min-width: 861px)', () => {
        const dist = () => Math.max(0, track.scrollWidth - innerWidth);
        G.to(track, {
          x: () => -dist(), ease: 'none',
          scrollTrigger: { trigger: hs, pin: true, start: 'top top', end: () => '+=' + dist(), scrub: 1, invalidateOnRefresh: true, anticipatePin: 1, onUpdate: (s) => setCount(s.progress) }
        });
        G.from(cards, { y: 80, opacity: 0, duration: 1.2, ease: 'expo.out', stagger: 0.08, scrollTrigger: { trigger: hs, start: 'top 70%' } });
      });
      mm.add('(max-width: 860px)', () => {
        const vp = $('.hs-viewport', hs);
        const on = () => setCount(vp.scrollLeft / Math.max(1, vp.scrollWidth - vp.clientWidth));
        vp.addEventListener('scroll', on, { passive: true }); on();
        return () => vp.removeEventListener('scroll', on);
      });
    }

    // números contadores
    counters(false);
  }

  function counters(instant) {
    $$('[data-count]').forEach((el) => {
      const end = +el.dataset.count; const pad = +(el.dataset.pad || 0);
      const fmt = (v) => String(Math.round(v)).padStart(pad, '0');
      if (instant) { el.textContent = fmt(end); return; }
      const o = { v: 0 };
      G.to(o, { v: end, duration: 1.8, ease: 'power3.out', onUpdate: () => (el.textContent = fmt(o.v)), scrollTrigger: { trigger: el, start: 'top 90%' } });
    });
  }

  /* ---------------- carruseles móviles con indicador ---------------- */
  $$('[data-swipe]').forEach((el) => {
    const hint = el.nextElementSibling && el.nextElementSibling.classList.contains('swipe-hint') ? el.nextElementSibling : null;
    if (!hint) return;
    const b = $('b', hint); const c = $('.sw-count', hint);
    const update = () => {
      const items = $$(':scope > :not(.hide)', el);
      const max = Math.max(1, el.scrollWidth - el.clientWidth);
      const p = el.scrollLeft / max;
      b.style.transform = `scaleX(${Math.max(1 / items.length, p)})`;
      const w = items[0] ? items[0].getBoundingClientRect().width + 12 : 1;
      c.textContent = `${Math.min(items.length, Math.round(el.scrollLeft / w) + 1)} / ${items.length}`;
    };
    el.addEventListener('scroll', update, { passive: true });
    el._update = update; update();
  });

  /* ---------------- filtro de proyectos ---------------- */
  const tabs = $$('.tab');
  tabs.forEach((t) => t.addEventListener('click', () => {
    tabs.forEach((x) => x.classList.remove('active'));
    t.classList.add('active');
    t.scrollIntoView({ inline: 'center', block: 'nearest', behavior: 'smooth' });
    const f = t.dataset.filter;
    const list = $('.projects');
    const items = $$('.project', list);
    G.to(items, {
      opacity: 0, y: 20, duration: 0.25, ease: 'power2.in', onComplete: () => {
        items.forEach((p) => p.classList.toggle('hide', f !== 'all' && p.dataset.cat !== f));
        list.scrollLeft = 0;
        G.fromTo(items.filter((p) => !p.classList.contains('hide')), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.7, ease: 'expo.out', stagger: 0.06 });
        list._update && list._update();
        ST.refresh();
      }
    });
  }));

  /* ---------------- cursor, magnético, tilt, imagen flotante ---------------- */
  if (fine && !reduce) {
    const dot = $('.cursor'); const ring = $('.cursor-ring'); const label = $('span', ring);
    const dx = G.quickTo(dot, 'x', { duration: 0.12 }); const dy = G.quickTo(dot, 'y', { duration: 0.12 });
    const rx = G.quickTo(ring, 'x', { duration: 0.5, ease: 'power3.out' }); const ry = G.quickTo(ring, 'y', { duration: 0.5, ease: 'power3.out' });
    addEventListener('mousemove', (e) => { dx(e.clientX); dy(e.clientY); rx(e.clientX); ry(e.clientY); });
    d.addEventListener('mouseover', (e) => {
      const lab = e.target.closest('[data-cursor]');
      const link = e.target.closest('a, button, .tab');
      ring.classList.toggle('is-label', !!lab);
      ring.classList.toggle('is-hover', !lab && !!link);
      if (lab) label.textContent = lab.dataset.cursor;
    });
    d.addEventListener('mouseleave', () => { ring.classList.add('is-hidden'); dot.classList.add('is-hidden'); });
    d.addEventListener('mouseenter', () => { ring.classList.remove('is-hidden'); dot.classList.remove('is-hidden'); });

    $$('.magnetic').forEach((el) => {
      const xTo = G.quickTo(el, 'x', { duration: 0.6, ease: 'power3.out' });
      const yTo = G.quickTo(el, 'y', { duration: 0.6, ease: 'power3.out' });
      el.addEventListener('mousemove', (e) => {
        const r = el.getBoundingClientRect();
        xTo((e.clientX - r.left - r.width / 2) * 0.3);
        yTo((e.clientY - r.top - r.height / 2) * 0.3);
      });
      el.addEventListener('mouseleave', () => { xTo(0); yTo(0); });
    });

    $$('.tilt').forEach((el) => {
      el.addEventListener('mousemove', (e) => {
        const r = el.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width - 0.5; const py = (e.clientY - r.top) / r.height - 0.5;
        G.to(el, { rotateY: px * 12, rotateX: -py * 12, transformPerspective: 900, duration: 0.6, ease: 'power3.out' });
      });
      el.addEventListener('mouseleave', () => G.to(el, { rotateY: 0, rotateX: 0, duration: 0.9, ease: 'elastic.out(1, .5)' }));
    });

    const hv = $('.hover-img');
    if (hv) {
      const img = $('img', hv);
      const hx = G.quickTo(hv, 'x', { duration: 0.6, ease: 'power3.out' });
      const hy = G.quickTo(hv, 'y', { duration: 0.6, ease: 'power3.out' });
      let lastX = 0;
      $$('.cap-list li').forEach((li) => {
        li.addEventListener('mouseenter', () => { img.src = li.dataset.img; G.to(hv, { opacity: 1, scale: 1, duration: 0.5, ease: 'expo.out' }); });
        li.addEventListener('mouseleave', () => G.to(hv, { opacity: 0, scale: 0.6, duration: 0.4, ease: 'power3.in' }));
        li.addEventListener('mousemove', (e) => {
          hx(e.clientX); hy(e.clientY);
          G.to(hv, { rotate: G.utils.clamp(-12, 12, (e.clientX - lastX) * 0.6), duration: 0.5 });
          lastX = e.clientX;
        });
      });
      G.set(hv, { scale: 0.6 });
    }
  }

  /* ---------------- varios ---------------- */
  $$('[data-top]').forEach((b) => b.addEventListener('click', () => goTo(0)));
  const form = $('#contact-form');
  form && form.addEventListener('submit', (e) => {
    e.preventDefault();
    const f = new FormData(form);
    const subject = `Contacto desde multisg.mx — ${f.get('nombre')}`;
    const body = `Nombre: ${f.get('nombre')}\nEmail: ${f.get('email')}\n\n${f.get('mensaje')}`;
    location.href = `mailto:gerenciacme@multisg.mx?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  });
  $$('[data-year]').forEach((el) => (el.textContent = new Date().getFullYear()));
  d.fonts && d.fonts.ready.then(() => ST.refresh());
  let rw = innerWidth;
  addEventListener('resize', () => { if (Math.abs(innerWidth - rw) > 80) { rw = innerWidth; ST.refresh(); } });
})();
