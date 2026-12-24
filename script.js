(function () {
  // Panchayat data. Fill in names and phone numbers only after they are confirmed
  // from the Gram Panchayat office. Leave a field empty and it shows as "Pending".
  const PANCHAYAT = {
    office: { name: 'Bila Gram Panchayat office', phone: '' },
    terms: [
      { period: '2025–2026', sarpanch: '', sachiv: '' },
      { period: '2020–2025', sarpanch: '', sachiv: '' },
      { period: '2015–2020', sarpanch: '', sachiv: '' },
      { period: '2010–2015', sarpanch: '', sachiv: '' },
      { period: '2005–2010', sarpanch: '', sachiv: '' },
      { period: '2000–2005', sarpanch: '', sachiv: '' }
    ]
  };

  function renderPanchayat() {
    const body = document.getElementById('terms-body');
    if (body) {
      PANCHAYAT.terms.forEach(function (term) {
        const tr = document.createElement('tr');
        const th = document.createElement('th');
        th.scope = 'row';
        th.textContent = term.period;
        tr.appendChild(th);
        [term.sarpanch, term.sachiv].forEach(function (name) {
          const td = document.createElement('td');
          if (name) {
            td.textContent = name;
          } else {
            td.textContent = 'Pending';
            td.className = 'pending';
          }
          tr.appendChild(td);
        });
        body.appendChild(tr);
      });
    }

    const nameEl = document.getElementById('office-name');
    const lineEl = document.getElementById('office-line');
    if (nameEl) nameEl.textContent = PANCHAYAT.office.name;
    if (lineEl) {
      if (PANCHAYAT.office.phone) {
        const a = document.createElement('a');
        a.href = 'tel:' + PANCHAYAT.office.phone.replace(/\s+/g, '');
        a.textContent = PANCHAYAT.office.phone;
        lineEl.appendChild(a);
      } else {
        lineEl.textContent = 'Office phone number will be added after confirmation.';
      }
    }
  }

  renderPanchayat();

  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('site-nav');

  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      const open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(open));
    });

    nav.addEventListener('click', function (event) {
      if (event.target.tagName === 'A' && nav.classList.contains('is-open')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  const links = Array.from(document.querySelectorAll('.site-nav a[href^="#"]'));
  const sections = links
    .map(function (link) { return document.querySelector(link.getAttribute('href')); })
    .filter(Boolean);

  if ('IntersectionObserver' in window && sections.length) {
    const observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          links.forEach(function (link) {
            link.classList.toggle('is-active', link.getAttribute('href') === '#' + entry.target.id);
          });
        }
      });
    }, { rootMargin: '-40% 0px -55% 0px' });

    sections.forEach(function (section) { observer.observe(section); });
  }
})();

if ('serviceWorker' in navigator) {
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('sw.js').catch(function () {});
  });
}
