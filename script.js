(function () {
  var root = document.documentElement;
  var THEMES = ['auto', 'light', 'dark'];

  // Office-bearer data. Fill in names only after they are confirmed from the Gram Panchayat office.
  var PANCHAYAT = {
    office: { phone: '' },
    terms: [
      { period: '2025–2026', sarpanch: '', sachiv: '' },
      { period: '2020–2025', sarpanch: '', sachiv: '' },
      { period: '2015–2020', sarpanch: '', sachiv: '' },
      { period: '2010–2015', sarpanch: '', sachiv: '' },
      { period: '2005–2010', sarpanch: '', sachiv: '' },
      { period: '2000–2005', sarpanch: '', sachiv: '' }
    ]
  };

  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) {} }
  function load(key) { try { return localStorage.getItem(key); } catch (e) { return null; } }

  // ----- Panchayat table -----
  function renderPanchayat() {
    var tbody = document.getElementById('terms-body');
    if (tbody) {
      var table = tbody.closest('table');
      var heads = table ? table.querySelectorAll('thead th') : [];
      var pending = tbody.getAttribute('data-pending') || 'Pending';
      PANCHAYAT.terms.forEach(function (term) {
        var tr = document.createElement('tr');
        var th = document.createElement('th');
        th.scope = 'row';
        th.textContent = term.period;
        tr.appendChild(th);
        [term.sarpanch, term.sachiv].forEach(function (name, i) {
          var td = document.createElement('td');
          if (heads[i + 1]) td.setAttribute('data-label', heads[i + 1].textContent);
          if (name) {
            td.textContent = name;
          } else {
            td.textContent = pending;
            td.className = 'pending';
          }
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
    }
    var lineEl = document.getElementById('office-line');
    if (lineEl && PANCHAYAT.office.phone) {
      var a = document.createElement('a');
      a.href = 'tel:' + PANCHAYAT.office.phone.replace(/\s+/g, '');
      a.textContent = PANCHAYAT.office.phone;
      lineEl.textContent = '';
      lineEl.appendChild(a);
    }
  }
  renderPanchayat();

  // ----- Theme (auto, light, dark) -----
  function applyTheme(value) {
    if (value === 'light' || value === 'dark') root.setAttribute('data-theme', value);
    else root.removeAttribute('data-theme');
  }
  function markTheme(value) {
    document.querySelectorAll('[data-theme-set]').forEach(function (btn) {
      btn.setAttribute('aria-pressed', String(btn.getAttribute('data-theme-set') === value));
    });
    document.querySelectorAll('[data-theme-cycle]').forEach(function (btn) {
      btn.setAttribute('data-state', value);
    });
  }
  function setTheme(value) {
    applyTheme(value);
    store('pv-theme', value);
    markTheme(value);
  }
  var savedTheme = load('pv-theme') || 'auto';
  setTheme(savedTheme);
  document.querySelectorAll('[data-theme-set]').forEach(function (btn) {
    btn.addEventListener('click', function () { setTheme(btn.getAttribute('data-theme-set')); });
  });
  document.querySelectorAll('[data-theme-cycle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var current = load('pv-theme') || 'auto';
      setTheme(THEMES[(THEMES.indexOf(current) + 1) % THEMES.length]);
    });
  });

  // ----- Colour palette -----
  function applyPalette(value) { root.setAttribute('data-palette', value || 'neem'); }
  function markPalette(value) {
    document.querySelectorAll('[data-palette-set]').forEach(function (btn) {
      btn.setAttribute('aria-pressed', String(btn.getAttribute('data-palette-set') === value));
    });
  }
  function setPalette(value) {
    applyPalette(value);
    store('pv-palette', value);
    markPalette(value);
  }
  var savedPalette = load('pv-palette') || 'neem';
  setPalette(savedPalette);
  document.querySelectorAll('[data-palette-set]').forEach(function (btn) {
    btn.addEventListener('click', function () { setPalette(btn.getAttribute('data-palette-set')); });
  });

  // ----- Language: remember the choice; on the first visit only, follow the saved or browser language -----
  document.querySelectorAll('.lang-seg a[data-code]').forEach(function (link) {
    link.addEventListener('click', function () {
      store('pv-lang', link.getAttribute('data-code'));
      try { sessionStorage.setItem('pv-manual', '1'); } catch (e) {}
    });
  });
  var current = root.getAttribute('data-page-lang');
  var browserHindi = (navigator.language || '').toLowerCase().indexOf('hi') === 0;
  var pref = load('pv-lang') || (browserHindi ? 'hi' : null);
  var manual = null;
  try { manual = sessionStorage.getItem('pv-manual'); } catch (e) {}
  if (pref && pref !== current && !manual) {
    var target = document.querySelector('.lang-seg a[data-code="' + pref + '"]');
    if (target) window.location.replace(target.getAttribute('href'));
  }

  // ----- Mobile menu -----
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  function closeMenu() {
    if (!nav || !toggle) return;
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) closeMenu();
    });
    document.addEventListener('click', function (event) {
      if (nav.classList.contains('is-open') &&
          !nav.contains(event.target) && !toggle.contains(event.target)) closeMenu();
    });
    window.addEventListener('resize', function () {
      if (window.matchMedia('(min-width: 960px)').matches) closeMenu();
    }, { passive: true });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && nav.classList.contains('is-open')) {
        closeMenu();
        toggle.focus();
      }
    });
  }

  // ----- Highlight the section in view -----
  var links = Array.prototype.slice.call(document.querySelectorAll('.nav-links a[href^="#"]'));
  var sections = links.map(function (link) { return document.querySelector(link.getAttribute('href')); })
    .filter(Boolean);
  if ('IntersectionObserver' in window && sections.length) {
    var observer = new IntersectionObserver(function (entries) {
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

  // ----- Offline support: service worker from the site root -----
  if ('serviceWorker' in navigator) {
    var src = document.querySelector('script[src$="script.js"]');
    var base = src ? new URL('.', src.src) : new URL('./', location.href);
    window.addEventListener('load', function () {
      navigator.serviceWorker.register(new URL('sw.js', base).href).catch(function () {});
    });
  }
})();
