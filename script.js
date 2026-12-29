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
document.querySelectorAll('.film[data-yt]').forEach(a => a.addEventListener('click', e => {
  if (!plain(e)) return;
  e.preventDefault();
  items = [];
  const f = document.createElement('iframe');
  f.src = `https://www.youtube-nocookie.com/embed/${a.dataset.yt}?autoplay=1&rel=0`;
  f.title = a.dataset.title; f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true;
  f.referrerPolicy = 'strict-origin-when-cross-origin';
  stage.replaceChildren(f);
  const l = document.createElement('a');
  l.href = a.href; l.target = '_blank'; l.rel = 'noopener'; l.textContent = 'Watch on YouTube';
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
