const body = document.body;
const powerToggle = document.querySelector('#power-toggle');
const contactForm = document.querySelector('#contact-form');
const formStatus = document.querySelector('#form-status');
const menuToggle = document.querySelector('.menu-toggle');
const mobileNav = document.querySelector('.mobile-nav');

const savedMode = localStorage.getItem('blueprint-mode') === 'true';
body.classList.toggle('blueprint-mode', savedMode);
if (powerToggle) powerToggle.checked = savedMode;

powerToggle?.addEventListener('change', () => {
  body.classList.toggle('blueprint-mode', powerToggle.checked);
  localStorage.setItem('blueprint-mode', powerToggle.checked);
});

menuToggle?.addEventListener('click', () => {
  const isOpen = body.classList.toggle('menu-open');
  menuToggle.setAttribute('aria-expanded', String(isOpen));
});

mobileNav?.querySelectorAll('a').forEach((link) => link.addEventListener('click', () => {
  body.classList.remove('menu-open');
  menuToggle?.setAttribute('aria-expanded', 'false');
}));

const revealObserver = new IntersectionObserver((entries, observer) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add('is-visible');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach((element) => revealObserver.observe(element));

const statsStrip = document.querySelector('.stats-strip');
const statsObserver = new IntersectionObserver((entries, observer) => {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    entry.target.querySelectorAll('[data-stat-value]').forEach((stat) => {
      const target = Number(stat.dataset.statValue);
      const suffix = stat.dataset.statSuffix;
      const start = performance.now();
      const duration = 1100;
      const update = (now) => {
        const progress = Math.min((now - start) / duration, 1);
        const current = Math.round(target * (1 - Math.pow(1 - progress, 3)));
        stat.textContent = `${current}${suffix}`;
        if (progress < 1) requestAnimationFrame(update);
      };
      requestAnimationFrame(update);
    });
    observer.unobserve(entry.target);
  });
}, { threshold: 0.35 });
if (statsStrip) statsObserver.observe(statsStrip);

const skillFilters = document.querySelectorAll('.skill-filter');
const skillModules = document.querySelectorAll('.chip-module[data-skill-group]');
skillFilters.forEach((filter) => filter.addEventListener('click', () => {
  const selected = filter.dataset.filter;
  skillFilters.forEach((button) => button.classList.toggle('is-active', button === filter));
  skillModules.forEach((module) => module.classList.toggle('is-filtered', selected !== 'all' && module.dataset.skillGroup !== selected));
}));

const counterObserver = new IntersectionObserver((entries, observer) => {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    const counter = entry.target;
    const target = parseInt(counter.dataset.value, 16);
    let current = 0;
    const tick = () => {
      current += 1;
      counter.textContent = `0x${current.toString(16).padStart(2, '0')}`;
      if (current < target) requestAnimationFrame(tick);
    };
    tick();
    observer.unobserve(counter);
  });
}, { threshold: 0.8 });
document.querySelectorAll('.hex-counter').forEach((counter) => {
  counter.dataset.value = counter.textContent.replace('0x', '');
  counterObserver.observe(counter);
});

contactForm?.addEventListener('submit', async (event) => {
  event.preventDefault();
  const submitButton = contactForm.querySelector('button');
  submitButton.disabled = true;
  formStatus.textContent = 'TRANSMITTING...';
  try {
    const response = await fetch('/api/contact', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(Object.fromEntries(new FormData(contactForm))) });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || result.detail || 'Transmission failed.');
    formStatus.textContent = result.message;
    contactForm.reset();
  } catch (error) {
    formStatus.textContent = error.message;
  } finally {
    submitButton.disabled = false;
  }
});
