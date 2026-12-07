// Gul barglari
(function(){
  const box = document.getElementById('petals');
  if (!box || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const n = innerWidth < 600 ? 14 : 26;
  for (let i = 0; i < n; i++) {
    const p = document.createElement('i');
    p.className = 'petal';
    p.style.left = Math.random() * 100 + '%';
    p.style.setProperty('--dx', (Math.random() * 160 - 80) + 'px');
    p.style.animationDuration = (9 + Math.random() * 10) + 's';
    p.style.animationDelay = (-Math.random() * 15) + 's';
    p.style.transform = 'scale(' + (0.6 + Math.random() * 0.9) + ')';
    box.appendChild(p);
  }
})();

// Paydo bo'lish animatsiyasi
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('show'); io.unobserve(e.target); }
}), { threshold: .15 });
document.querySelectorAll('.reveal').forEach((el, i) => {
  el.style.transitionDelay = (i % 4) * 0.12 + 's';
  io.observe(el);
});

// Countdown
(function(){
  const el = document.getElementById('count');
  const target = new Date(el.dataset.target).getTime();
  const pad = n => String(n).padStart(2, '0');
  function tick(){
    let s = Math.max(0, Math.floor((target - Date.now()) / 1000));
    document.getElementById('cd-d').textContent = pad(Math.floor(s / 86400));
    document.getElementById('cd-h').textContent = pad(Math.floor(s % 86400 / 3600));
    document.getElementById('cd-m').textContent = pad(Math.floor(s % 3600 / 60));
    document.getElementById('cd-s').textContent = pad(s % 60);
    if (s === 0) { document.getElementById('cdDone').hidden = false; clearInterval(t); }
  }
  tick();
  const t = setInterval(tick, 1000);
})();

// Musiqa
(function(){
  const btn = document.getElementById('musicBtn'), a = document.getElementById('bgm');
  function sync(){ btn.classList.toggle('on', !a.paused); }
  btn.addEventListener('click', () => {
    if (a.paused) a.play().then(sync).catch(() => {}); else { a.pause(); sync(); }
  });
  // Brauzerlar avtomatik ijroga ruxsat bermaydi: birinchi teginishda yoqamiz
  const first = () => { a.play().then(sync).catch(() => {}); };
  addEventListener('pointerdown', first, { once: true });
})();

// Tilaklar
(function(){
  const form = document.getElementById('wishForm'), msg = document.getElementById('wishMsg'),
        list = document.getElementById('wishList');
  form.addEventListener('submit', async e => {
    e.preventDefault();
    msg.className = 'msg'; msg.textContent = 'Yuborilmoqda...';
    try {
      const r = await fetch('/wish/', { method: 'POST', body: new FormData(form) });
      const j = await r.json();
      if (!r.ok || !j.ok) throw new Error(j.error || 'Xatolik');
      if (j.name) {
        const li = document.createElement('li');
        li.innerHTML = '<b></b><p></p>';
        li.querySelector('b').textContent = j.name;
        li.querySelector('p').textContent = j.text;
        list.prepend(li);
      }
      form.reset();
      msg.textContent = 'Rahmat! Tilagingiz yuborildi ♡';
    } catch (err) {
      msg.className = 'msg err'; msg.textContent = err.message || 'Xatolik, qayta urinib ko\'ring.';
    }
  });
})();
