/* Motion for energieplichtalkmaar.nl
   GSAP (ScrollTrigger, SplitText) for scroll and text effects, Lenis for smooth wheel scrolling.
   Runs only when the page set the "gs" class (no reduced-motion preference). Without it, or if a
   library fails to load, the page keeps its plain CSS reveals. */
(() => {
  const d = document.documentElement;
  const G = window.gsap, ST = window.ScrollTrigger, Split = window.SplitText;
  if (!d.classList.contains('gs') || !G || !ST || !Split) { d.classList.remove('gs'); return; }
  window.gsapReady = true;
  G.registerPlugin(ST, Split);
  const ease = 'expo.out';
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* Smooth scrolling for wheel and trackpad. Touch keeps the phone's own scrolling. */
  let lenis = null;
  if (window.Lenis) {
    lenis = new Lenis({ lerp: 0.11 });
    lenis.on('scroll', ST.update);
    G.ticker.add(t => lenis.raf(t * 1000));
    G.ticker.lagSmoothing(0);
    document.addEventListener('click', e => {
      const a = e.target.closest('a[href^="#"]');
      if (!a || e.defaultPrevented || e.button > 0 || e.metaKey || e.ctrlKey) return;
      const id = decodeURIComponent(a.getAttribute('href').slice(1));
      const t = id ? document.getElementById(id) : null;
      if (!t) return;
      e.preventDefault();
      history.pushState(null, '', '#' + id);
      lenis.scrollTo(t, { duration: 1.25, onComplete: () => {
        if (!t.hasAttribute('tabindex') && !/^(A|BUTTON|INPUT|SELECT|TEXTAREA)$/.test(t.tagName)) t.setAttribute('tabindex', '-1');
        t.focus({ preventScroll: true });
      } });
    });
  }

  /* Each big figure gets an inner line that can rise out of view (moved, not rebuilt, so counters keep their element). */
  document.querySelectorAll('.reasons .big').forEach(big => {
    const m = document.createElement('span'); m.className = 'bm';
    while (big.firstChild) m.appendChild(big.firstChild);
    big.appendChild(m);
  });

  /* Numbers count up when they come into view. */
  const counters = [...document.querySelectorAll('[data-count]')].map(el => {
    const to = +el.dataset.count, o = { v: 0 };
    /* Screen readers and search engines get the real figure, never the 0 the animation starts from. */
    const sr = document.createElement('span'); sr.className = 'sr'; sr.textContent = el.textContent;
    el.before(sr); el.setAttribute('aria-hidden', 'true');
    const fin = el.textContent;
    const out = () => { el.textContent = Math.round(o.v).toLocaleString('nl-NL'); };
    out();
    return { el, fin, out, run: () => G.to(o, { v: to, duration: to > 100 ? 1.8 : 1.1, ease: 'power3.out', onUpdate: out,
      scrollTrigger: { trigger: el, start: 'top 92%', once: true } }) };
  });
  /* Hold each final width while counting, so the words next to a number never shift.
     Measured once the fonts are in: all writes first, then all reads, so the page lays out only once. */
  const lockCounters = () => {
    counters.forEach(c => { c.el.style.display = 'inline-block'; c.el.textContent = c.fin; });
    const w = counters.map(c => c.el.getBoundingClientRect().width);
    counters.forEach((c, i) => { c.el.style.minWidth = w[i] + 'px'; c.out(); c.run(); });
  };

  const start = () => {
    /* Hero: the headline rises letter by letter out of its own line. */
    const h1 = document.querySelector('.name');
    const hs = h1 ? Split.create(h1, { type: 'chars' }) : null;
    d.classList.add('gs-on');
    const tl = G.timeline({ defaults: { ease } });
    tl.fromTo('.hero-photo img', { scale: 1.16 }, { scale: 1.06, duration: 2.4 }, 0);
    if (hs) tl.from(hs.chars, { yPercent: 118, duration: 1.2, stagger: 0.026 }, 0.12);
    tl.from('.hero-row > *', { y: 26, opacity: 0, duration: 1, stagger: 0.09 }, 0.55)
      .from('.topbar', { opacity: 0, duration: 1 }, 0.7);
    /* The photo pushes in slowly while the page scrolls away from it. */
    G.to('.hero-photo img', { scale: 1.18, ease: 'none',
      scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });

    /* Section headings: words rise out of their lines. */
    document.querySelectorAll('main h2').forEach(el => {
      el.classList.remove('rv');
      Split.create(el, { type: 'words,lines', mask: 'lines', linesClass: 'ln', autoSplit: true, onSplit(self) {
        if (el.dataset.seen) return;
        return G.from(self.words, { yPercent: 115, duration: 1.05, ease, stagger: 0.05,
          scrollTrigger: { trigger: el, start: 'top 88%', once: true, onEnter: () => { el.dataset.seen = '1'; } } });
      } });
    });

    /* Why now: the rule draws across, then the big figure rises into place. */
    document.querySelectorAll('.reasons li').forEach((li, i) => {
      const big = li.querySelector('.big');
      li.classList.remove('rv');
      const t = G.timeline({ delay: i * 0.12, scrollTrigger: { trigger: li, start: 'top 88%', once: true } });
      t.fromTo(li, { '--rule': 0 }, { '--rule': 1, duration: 1.1, ease: 'power3.inOut' })
        .from(big.firstChild, { yPercent: 110, duration: 1, ease }, 0.25)
        .from(li.querySelectorAll('h3, p:not(.big)'), { y: 20, opacity: 0, duration: 0.9, ease, stagger: 0.08 }, 0.4);
    });
    lockCounters();

    /* How it goes: each step slides in from the left, a little further each time. */
    document.querySelectorAll('.stair li').forEach((li, i) => {
      li.classList.remove('rv');
      G.from(li, { x: -40 - i * 16, opacity: 0, duration: 1.15, ease,
        scrollTrigger: { trigger: li, start: 'top 90%', once: true } });
    });

    /* Photos settle as they pass through the screen. */
    document.querySelectorAll('.pic img').forEach(img => {
      G.fromTo(img, { scale: 1.12 }, { scale: 1, ease: 'none',
        scrollTrigger: { trigger: img.closest('.pic'), start: 'top bottom', end: 'bottom 35%', scrub: true } });
    });

    /* The big name in the footer grows into its full width. */
    const f = document.querySelector('.f-name');
    if (f) G.fromTo(f, { scale: 0.86 }, { scale: 1, ease: 'none',
      scrollTrigger: { trigger: f, start: 'top bottom', end: 'bottom 85%', scrub: true } });

    /* Buttons lean a little towards the pointer. */
    if (fine) document.querySelectorAll('.btn').forEach(b => {
      const x = G.quickTo(b, 'x', { duration: 0.5, ease: 'power3.out' });
      const y = G.quickTo(b, 'y', { duration: 0.5, ease: 'power3.out' });
      b.addEventListener('pointermove', e => {
        const r = b.getBoundingClientRect();
        x((e.clientX - r.left - r.width / 2) * 0.18);
        y((e.clientY - r.top - r.height / 2) * 0.28);
      });
      b.addEventListener('pointerleave', () => { x(0); y(0); });
    });

    ST.refresh();
  };

  const fontsReady = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
  Promise.race([fontsReady, new Promise(r => setTimeout(r, 1200))]).then(start);
})();
