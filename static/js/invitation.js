(() => {
    'use strict';


    const cover = document.querySelector('[data-cover]');
    const video = cover?.querySelector('[data-cover-video]');
    if (video && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        const INTRO_MS = 2000;
        const play = () => {
            video.muted = true;
            video.play().catch(() => {
                cover.addEventListener('click', () => video.play().catch(() => {}), {once: true});
            });
        };

        video.addEventListener('playing', () => cover.classList.add('is-playing'), {once: true});
        setTimeout(play, INTRO_MS);
    }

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
            const id = setInterval(() => {
                if (!tick()) clearInterval(id);
            }, 1000);
        }
    }

    document.querySelector('[data-scroll-next]')?.addEventListener('click', (e) => {
        e.currentTarget.closest('.screen').nextElementSibling?.scrollIntoView({behavior: 'smooth'});
    });


    const form = document.getElementById('rsvp-form');
    if (form) {
        const yesOnly = form.querySelectorAll('[data-yes-only]');
        const toggleYesOnly = () => {
            const attending = form.elements.rsvp_status.value === 'YES';
            yesOnly.forEach((el) => { el.hidden = !attending; });
        };
        form.addEventListener('change', toggleYesOnly);
        toggleYesOnly();
        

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
        }, {root: scroller, threshold: 0.25});
        scroller.querySelectorAll('.screen').forEach((s) => io.observe(s));
    }

    const carousel = document.querySelector('[data-carousel]');
    if (carousel && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        const DURATION = 1500;
        const PAUSE = 3000;
        let timer, frame;

        const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);

        const stop = () => {
            clearTimeout(timer);
            cancelAnimationFrame(frame);
            carousel.style.scrollSnapType = '';
        };

        const start = () => {
            stop();
            timer = setTimeout(next, PAUSE);
        };

        const next = () => {
            const [first, second] = carousel.children;
            if (!second) return;
            const from = carousel.scrollLeft;
            const max = carousel.scrollWidth - carousel.clientWidth;
            const to = from >= max - 2 ? 0 : Math.min(from + second.offsetLeft - first.offsetLeft, max);
            let begin;

            carousel.style.scrollSnapType = 'none';
            const step = (now) => {
                begin ??= now;
                const t = Math.min((now - begin) / DURATION, 1);
                carousel.scrollLeft = from + (to - from) * ease(t);
                if (t < 1) frame = requestAnimationFrame(step);
                else start();
            };
            frame = requestAnimationFrame(step);
        };

        carousel.addEventListener('touchstart', stop, {passive: true});
        carousel.addEventListener('touchend', start);
        carousel.addEventListener('touchcancel', start);
        carousel.addEventListener('wheel', start, {passive: true});
        start();
    }
})();