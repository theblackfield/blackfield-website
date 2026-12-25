// Theme, motion, three-question journey, search, tabs, insights pager, back-to-top and email-based forms.
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

// Search
const search = $('.search'), input = $('#q'), results = $('#results');
const render = () => {
  const q = input.value.trim().toLowerCase();
  const hits = window.PAGES.filter(p => (p.t + ' ' + p.k).toLowerCase().includes(q)).slice(0, 8);
  results.innerHTML = hits.length
    ? hits.map(p => `<li><a href="${p.u}">${p.t}</a></li>`).join('')
    : '<li>No pages match. Try “consulting” or “governance”.</li>';
};
const opener = $('.search-btn');
const setSearch = on => { search.hidden = !on; if (on) { input.value = ''; render(); input.focus(); } else opener.focus(); };
opener.addEventListener('click', () => { setSearch(true); });
$('.search .close').addEventListener('click', () => setSearch(false));
input.addEventListener('input', render);
addEventListener('keydown', e => {
  if (e.key === 'Escape') { if (!search.hidden) setSearch(false); }
  if (e.key === 'Tab' && !search.hidden) {
    const f = $$('button,input,a', search), first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }
});

// Insights pager (three cards a page)
const pager = $('.pager');
if (pager) {
  const cards = $$('.cards .card'), pages = Math.ceil(cards.length / 3);
  let page = 0;
  const show = n => {
    page = n;
    cards.forEach((c, i) => c.hidden = Math.floor(i / 3) !== page);
    $$('button', pager).forEach((b, i) => {
      if (i < pages) b.setAttribute('aria-current', i === page);
      else b.disabled = page === pages - 1;
    });
  };
  pager.innerHTML = Array.from({ length: pages }, (_, i) => `<button type="button" aria-label="Page ${i + 1}">${i + 1}</button>`).join('')
    + '<button type="button" aria-label="Next page">›</button>';
  $$('button', pager).forEach((b, i) => b.addEventListener('click', () => show(i < pages ? i : page + 1)));
  show(0);
}

// Forms: there is no server yet, so they prepare an email in the visitor's mail app.
$$('form[data-mail]').forEach(form => form.addEventListener('submit', e => {
  e.preventDefault();
  const body = [...new FormData(form)].map(([k, v]) => `${k}: ${v}`).join('\n');
  location.href = `mailto:${window.EMAIL}?subject=${encodeURIComponent(form.dataset.mail)}&body=${encodeURIComponent(body)}`;
  $('.note', form).textContent = `Your email app should open with the message ready to send. If it doesn't, write to ${window.EMAIL}.`;
}));

// Back to top
const top_ = $('.totop');
addEventListener('scroll', () => top_.hidden = scrollY < 700, { passive: true });
top_.addEventListener('click', () => {
  top_.classList.add('launch');
  setTimeout(() => top_.classList.remove('launch'), 900);
  scrollTo({ top: 0 });
});

const still = matchMedia('(prefers-reduced-motion: reduce)');
const root = document.documentElement;

// Light / dark theme, revealed as a circle from the button
const themeBtn = $('.theme-btn');
const label = () => themeBtn.setAttribute('aria-label', `Switch to ${root.dataset.theme === 'dark' ? 'light' : 'dark'} theme`);
label();
themeBtn.addEventListener('click', () => {
  const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
  const apply = () => { root.dataset.theme = next; try { localStorage.setItem('bf-theme', next); } catch (e) {} label(); };
  if (!document.startViewTransition || still.matches) return apply();
  const r = themeBtn.getBoundingClientRect();
  root.style.setProperty('--tx', r.left + r.width / 2 + 'px');
  root.style.setProperty('--ty', r.top + r.height / 2 + 'px');
  document.startViewTransition(apply);
});

// Keep the current menu item in view when the menu row scrolls sideways
const nav = $('.nav'), here = $('[aria-current]', nav);
if (here) nav.scrollLeft = here.offsetLeft - nav.offsetLeft - 16;

// Reveal once as blocks come into view
const io = new IntersectionObserver(list => list.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
$$('[data-reveal]').forEach(el => io.observe(el));

// Photo cards slide right to left; one clock drives the slide and its progress bar
$$('.stagebox').forEach(box => {
  const items = [...box.children], n = items.length, host = box.closest('section');
  const delay = +box.dataset.rotate, dots = $('.dots', host);
  let cur = 0, done = 0, last = 0, raf = 0, visible = false, hover = false;
  dots.innerHTML = items.map(el => `<button type="button" aria-label="Show ${$('strong', el).textContent}"><i><b></b></i></button>`).join('');
  const bars = $$('b', dots);
  const paint = () => bars[cur].style.transform = `scaleX(${still.matches ? 1 : done / delay})`;
  const place = () => {
    items.forEach((el, i) => {
      const half = Math.floor(n / 2), o = ((i - cur + half + n) % n) - half, was = +el.dataset.o;
      el.classList.toggle('jump', Math.abs(o - was) > 1);   // wrapping round: move unseen
      el.dataset.o = o; el.dataset.d = Math.min(Math.abs(o), 3); el.style.setProperty('--o', o);
      el.tabIndex = o === 0 ? 0 : -1;
    });
    [...dots.children].forEach((d, i) => d.setAttribute('aria-current', i === cur));
  };
  const go = i => { cur = (i + n) % n; done = 0; place(); paint(); };
  const moving = () => visible && !hover && !still.matches && !document.hidden;
  const tick = now => {
    done += Math.min(now - last, 100); last = now;       // holds its place while off screen
    if (done >= delay) go(cur + 1); else paint();
    raf = requestAnimationFrame(tick);
  };
  const run = () => {
    cancelAnimationFrame(raf);
    if (moving()) { last = performance.now(); raf = requestAnimationFrame(tick); }
  };
  place(); paint();
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; run(); }, { threshold: .2 }).observe(box);
  document.addEventListener('visibilitychange', run);
  [...dots.children].forEach((d, i) => d.addEventListener('click', () => go(i)));
  $('.prev', host).addEventListener('click', () => go(cur - 1));
  $('.next', host).addEventListener('click', () => go(cur + 1));
  box.addEventListener('focusin', e => { if (e.target.matches(':focus-visible')) { hover = true; go(items.indexOf(e.target)); run(); } });
  box.addEventListener('focusout', () => { hover = false; run(); });
  // swipe, and a click on a side card brings it to the middle
  let x = null, swiped = false;
  box.addEventListener('pointerdown', e => { x = e.clientX; swiped = false; });
  box.addEventListener('pointerup', e => { if (x !== null && Math.abs(e.clientX - x) > 40) { swiped = true; go(cur + (e.clientX < x ? 1 : -1)); } x = null; });
  items.forEach((el, i) => el.addEventListener('click', e => { if (swiped || i !== cur) { e.preventDefault(); if (!swiped) go(i); } }));
});

// Question rows: the tag crossing the middle lights up
$$('.lane').forEach(lane => {
  const spot = new IntersectionObserver(list => list.forEach(e => e.target.classList.toggle('lit', e.isIntersecting)),
    { root: lane, rootMargin: '0px -49.5% 0px -49.5%', threshold: 0 });
  $$('li', lane).forEach(li => spot.observe(li));
});

const header = $('.header'), heroImg = $('.hero>img');

// Scroll effects
let ticking = false;
const frame = () => {
  ticking = false;
  header.classList.toggle('slim', scrollY > 40 ? true : scrollY < 8 ? false : header.classList.contains('slim'));
  if (heroImg && !still.matches && scrollY < innerHeight) heroImg.style.translate = `0 ${scrollY * .22}px`;
};
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
frame();
