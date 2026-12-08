(() => {
  'use strict';

 
  const box = document.getElementById('countdown');
  if (box) {
    const target = new Date(box.dataset.target).getTime();
    const el = (u) => box.querySelector(`[data-unit="${u}"]`);
    const pad = (n) => String(n).padStart(2, '0');
    const tagline = box.querySelector('[data-tagline]');

    const tick = () => {
      const diff = target - Date.now();
      if (diff <= 0) {
        ['days', 'hours', 'minutes', 'seconds'].forEach((u) => (el(u).textContent = '00'));
        if (tagline) tagline.textContent = 'Вече сме женени! Благодарим ви!';
        return false;
      }
      const s = Math.floor(diff / 1000);
      el('days').textContent = pad(Math.floor(s / 86400));
      el('hours').textContent = pad(Math.floor((s % 86400) / 3600));
      el('minutes').textContent = pad(Math.floor((s % 3600) / 60));
      el('seconds').textContent = pad(s % 60);
      return true;
    };
    if (tick()) {
      const id = setInterval(() => { if (!tick()) clearInterval(id); }, 1000);
    }
  }

  document.querySelector('[data-scroll-next]')?.addEventListener('click', (e) => {
    e.currentTarget.closest('.screen').nextElementSibling?.scrollIntoView({ behavior: 'smooth' });
  });


  const form = document.getElementById('rsvp-form');
  if (form) {
    const select = form.querySelector('select');
    const dietary = document.getElementById('dietary-field');
    const toggleDietary = () => {
      const declined = ['NO'].includes(select.value);
      dietary.hidden = declined;
    };
    if (select && dietary) {
      select.addEventListener('change', toggleDietary);
      toggleDietary();
    }
    form.addEventListener('submit', () => {
      const btn = form.querySelector('.btn-submit');
      btn.disabled = true;
      btn.textContent = 'ИЗПРАЩАНЕ...';
    });
  }

 const scroller = document.getElementById('scroll-container');
  if (scroller && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('js');

    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => e.target.classList.toggle('is-visible', e.isIntersecting));
    }, { root: scroller, threshold: 0.25 });
    scroller.querySelectorAll('.screen').forEach((s) => io.observe(s));
  }


})();
