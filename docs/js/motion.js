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
  if (window.Lenis) {
    const lenis = new Lenis({ lerp: 0.11 });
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
      /* Lenis keeps the page's scroll-padding, so the section lands just under the header. */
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
    /* Even-width digits while counting (no jitter), normal digits once it stops. */
    return { el, fin, out, run: () => G.to(o, { v: to, duration: to > 100 ? 1.8 : 1.1, ease: 'power3.out', onUpdate: out,
      onComplete: () => el.classList.remove('tick'),
      scrollTrigger: { trigger: el, start: 'top 92%', once: true } }) };
  });
  /* Hold each final width while counting, so the words next to a number never shift.
     Measured once the fonts are in: all writes first, then all reads, so the page lays out only once. */
  const lockCounters = () => {
    counters.forEach(c => { c.el.style.display = 'inline-block'; c.el.classList.add('tick'); c.el.textContent = c.fin; });
    const w = counters.map(c => c.el.getBoundingClientRect().width);
    counters.forEach((c, i) => { c.el.style.minWidth = w[i] + 'px'; c.out(); c.run(); });
  };

  const start = () => {
    /* Hero: the photo settles, the headline rises word by word out of its lines, the rest follows. */
    const h1 = document.querySelector('.name');
    const hs = h1 ? Split.create(h1, { type: 'words,lines', mask: 'lines', linesClass: 'ln' }) : null;
    d.classList.add('gs-on');
    const tl = G.timeline({ defaults: { ease } });
    tl.fromTo('.hero-photo img', { scale: 1.12 }, { scale: 1.02, duration: 2.6 }, 0);
    if (hs) tl.from(hs.words, { yPercent: 115, duration: 1.25, stagger: 0.07 }, 0.1);
    /* The lead paragraph comes in with CSS from the first paint (it is the largest text on a phone). */
    tl.from(['.hero-cta', '.hero-alt', '.hero-facts'], { y: 26, opacity: 0, duration: 1.1, stagger: 0.07 }, 0.3)
      .from('.bar', { opacity: 0, duration: 0.9 }, 0.45);
    /* While the page scrolls away, the photo drifts and the text fades a little. */
    G.to('.hero-photo img', { yPercent: 7, scale: 1.08, ease: 'none',
      scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });
    G.to('.hero-in', { y: -60, opacity: 0.35, ease: 'none',
      scrollTrigger: { trigger: '.hero', start: '35% top', end: 'bottom top', scrub: true } });

    /* Section headings: words rise out of their lines. */
    document.querySelectorAll('main h2').forEach(el => {
      el.classList.remove('rv');
      Split.create(el, { type: 'words,lines', mask: 'lines', linesClass: 'ln', autoSplit: true, onSplit(self) {
        if (el.dataset.seen) return;
        return G.from(self.words, { yPercent: 115, duration: 1.05, ease, stagger: 0.05,
          scrollTrigger: { trigger: el, start: 'top 88%', once: true, onEnter: () => { el.dataset.seen = '1'; } } });
      } });
    });

    /* Why now: each tile rises, then its big figure comes up out of its line. */
    document.querySelectorAll('.reasons li').forEach((li, i) => {
      const big = li.querySelector('.big');
      li.classList.remove('rv');
      const t = G.timeline({ delay: (i % 2) * 0.1, scrollTrigger: { trigger: li, start: 'top 90%', once: true } });
      t.from(li, { y: 40, opacity: 0, duration: 1.1, ease })
        .from(big.firstChild, { yPercent: 110, duration: 1, ease }, 0.2)
        .from(li.querySelectorAll('h3, p:not(.big)'), { y: 16, opacity: 0, duration: 0.9, ease, stagger: 0.08 }, 0.35);
    });
    lockCounters();

    /* How it goes: the yellow line draws across, the tiles follow it. */
    const stair = document.querySelector('.stair');
    if (stair) {
      G.fromTo(stair, { '--draw': 0 }, { '--draw': 1, ease: 'none',
        scrollTrigger: { trigger: stair, start: 'top 85%', end: 'top 35%', scrub: true } });
      stair.querySelectorAll('li').forEach((li, i) => {
        li.classList.remove('rv');
        G.from(li, { y: 50, opacity: 0, duration: 1.1, ease, delay: i * 0.09,
          scrollTrigger: { trigger: stair, start: 'top 82%', once: true } });
      });
    }

    /* When: the timeline line grows as you read down. */
    const tln = document.querySelector('.timeline');
    if (tln) G.fromTo(tln, { '--draw': 0 }, { '--draw': 1, ease: 'none',
      scrollTrigger: { trigger: tln, start: 'top 75%', end: 'bottom 60%', scrub: true } });

    /* Photos settle inside their frames as they pass through the screen. */
    document.querySelectorAll('.pic img').forEach(img => {
      G.fromTo(img, { scale: 1.14 }, { scale: 1, ease: 'none',
        scrollTrigger: { trigger: img.closest('.pic'), start: 'top bottom', end: 'bottom 40%', scrub: true } });
    });

    /* The name in the footer rises into place. */
    const f = document.querySelector('.f-name');
    if (f) G.fromTo(f, { yPercent: 40 }, { yPercent: 0, ease: 'none',
      scrollTrigger: { trigger: f.closest('.foot'), start: 'top bottom', end: 'bottom bottom', scrub: true } });

    /* Main buttons lean a little towards the pointer. */
    if (fine) document.querySelectorAll('.hero .btn, .panel .btn').forEach(b => {
      const x = G.quickTo(b, 'x', { duration: 0.5, ease: 'power3.out' });
      const y = G.quickTo(b, 'y', { duration: 0.5, ease: 'power3.out' });
      b.addEventListener('pointermove', e => {
        const r = b.getBoundingClientRect();
        x((e.clientX - r.left - r.width / 2) * 0.16);
        y((e.clientY - r.top - r.height / 2) * 0.26);
      });
      b.addEventListener('pointerleave', () => { x(0); y(0); });
    });

    ST.refresh();
  };

  const fontsReady = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
  Promise.race([fontsReady, new Promise(r => setTimeout(r, 1200))]).then(start);
})();
