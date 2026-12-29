const view = document.getElementById('view'), stage = view.querySelector('.stage'), cap = view.querySelector('.cap');
let items = [], at = 0;

function show(i) {
  at = (i + items.length) % items.length;
  const src = items[at], im = new Image();
  im.src = src.href; im.alt = src.querySelector('img').alt;
  stage.replaceChildren(im);
  cap.textContent = `${src.closest('section').dataset.title}, ${at + 1} of ${items.length}`;
}
function plain(e) { return !(e.metaKey || e.ctrlKey || e.shiftKey); }

document.querySelectorAll('.frames a').forEach(a => a.addEventListener('click', e => {
  if (!plain(e)) return;
  e.preventDefault();
  items = [...a.parentElement.children];
  view.classList.remove('filmview');
  show(items.indexOf(a));
  view.showModal();
}));
document.querySelectorAll('.film[data-yt], .film[data-vimeo]').forEach(a => a.addEventListener('click', e => {
  if (!plain(e)) return;
  e.preventDefault();
  items = [];
  const f = document.createElement('iframe');
  const vm = a.dataset.vimeo;
  f.src = vm ? `https://player.vimeo.com/video/${vm}?title=0&byline=0&portrait=0&autoplay=1` : `https://www.youtube-nocookie.com/embed/${a.dataset.yt}?autoplay=1&rel=0`;
  f.title = a.dataset.title; f.allow = 'autoplay; fullscreen; encrypted-media; picture-in-picture'; f.allowFullscreen = true;
  f.referrerPolicy = 'strict-origin-when-cross-origin';
  stage.replaceChildren(f);
  const l = document.createElement('a');
  l.href = a.href; l.target = '_blank'; l.rel = 'noopener'; l.textContent = vm ? 'Watch on Vimeo' : 'Watch on YouTube';
  cap.replaceChildren(l);
  view.classList.add('filmview');
  view.showModal();
}));
view.querySelector('.x').onclick = () => view.close();
view.querySelector('.prev').onclick = () => show(at - 1);
view.querySelector('.next').onclick = () => show(at + 1);
view.addEventListener('close', () => { if (!view.open) stage.replaceChildren(); });
stage.addEventListener('click', e => { if (e.target === stage) view.close(); });
view.addEventListener('keydown', e => {
  if (!items.length) return;
  if (e.key === 'ArrowRight') show(at + 1);
  if (e.key === 'ArrowLeft') show(at - 1);
});
let sx = 0;
stage.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
stage.addEventListener('touchend', e => {
  const d = e.changedTouches[0].clientX - sx;
  if (items.length && Math.abs(d) > 50) show(at + (d < 0 ? 1 : -1));
});

if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const io = new IntersectionObserver(es => es.forEach(({ target, isIntersecting }) =>
    isIntersecting ? target.play().catch(() => {}) : target.pause()), { threshold: .3 });
  document.querySelectorAll('.row video').forEach(v => io.observe(v));
}

// Portraits start shortened; "See more" opens them all. Without JavaScript everything shows.
const fold = document.getElementById('fold'), more = document.querySelector('.seemore button');
function setFold(shut) {
  fold.classList.toggle('shut', shut);
  [...fold.children].forEach((s, i) => { s.inert = shut && i > 1; });
  more.textContent = shut ? 'See more' : 'See less';
  more.setAttribute('aria-expanded', !shut);
}
function openFor(hash) {
  const t = hash.length > 1 && document.getElementById(hash.slice(1));
  if (!t || !fold.contains(t) || !fold.classList.contains('shut')) return;
  setFold(false);
  return t;
}
more.parentElement.hidden = false;
setFold(true);
openFor(location.hash)?.scrollIntoView();
more.onclick = () => {
  const shut = !fold.classList.contains('shut');
  setFold(shut);
  if (shut) more.scrollIntoView({ behavior: 'instant', block: 'center' });
};
document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', () => openFor(a.hash)));
addEventListener('hashchange', () => openFor(location.hash)?.scrollIntoView());
fold.addEventListener('focusin', e => {
  if (fold.classList.contains('shut') && e.target.getBoundingClientRect().top > fold.getBoundingClientRect().bottom - 40) setFold(false);
});

// The back-to-top arrow shows once the opening screen has scrolled away.
const toTop = document.querySelector('.totop');
new IntersectionObserver(([e]) => toTop.classList.toggle('off', e.isIntersecting)).observe(document.querySelector('.hero'));
