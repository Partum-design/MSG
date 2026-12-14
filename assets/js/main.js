(() => {
  // Header sólido al hacer scroll
  const header = document.querySelector('.header');
  const onScroll = () => header && header.classList.toggle('is-solid', window.scrollY > 40);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Menú móvil
  const mnav = document.querySelector('.mobile-nav');
  document.querySelectorAll('[data-menu]').forEach(btn =>
    btn.addEventListener('click', () => {
      const open = !mnav.classList.contains('open');
      mnav.classList.toggle('open', open);
      document.body.style.overflow = open ? 'hidden' : '';
    })
  );
  mnav && mnav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    mnav.classList.remove('open'); document.body.style.overflow = '';
  }));

  // Animaciones de entrada
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal, .process').forEach(el => io.observe(el));

  // Filtro de proyectos
  const tabs = document.querySelectorAll('.tab');
  tabs.forEach(t => t.addEventListener('click', () => {
    tabs.forEach(x => x.classList.remove('active'));
    t.classList.add('active');
    const f = t.dataset.filter;
    document.querySelectorAll('.project').forEach(p =>
      p.classList.toggle('hide', f !== 'all' && p.dataset.cat !== f)
    );
  }));

  // Formulario de contacto -> abre el correo con el mensaje
  const form = document.querySelector('#contact-form');
  form && form.addEventListener('submit', e => {
    e.preventDefault();
    const d = new FormData(form);
    const subject = `Contacto desde multisg.mx — ${d.get('nombre')}`;
    const body = `Nombre: ${d.get('nombre')}\nEmail: ${d.get('email')}\n\n${d.get('mensaje')}`;
    window.location.href = `mailto:gerenciacme@multisg.mx?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  });

  // Año
  document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
})();
