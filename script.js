(function () {
  var root = document.documentElement;

  // Office-bearer data. Fill in names only after they are confirmed from the Gram Panchayat office.
  // Empty fields show "Pending". Put the office phone in `phone` to make it tappable.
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

  // Theme and colour choices, remembered on this device
  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) {} }
  function load(key) { try { return localStorage.getItem(key); } catch (e) { return null; } }

  function applyTheme(value) {
    if (value === 'light' || value === 'dark') root.setAttribute('data-theme', value);
    else root.removeAttribute('data-theme');
  }
  function applyPalette(value) { root.setAttribute('data-palette', value || 'neem'); }

  var themeSel = document.getElementById('theme-select');
  var paletteSel = document.getElementById('palette-select');
  var savedTheme = load('pv-theme') || 'auto';
  var savedPalette = load('pv-palette') || 'neem';
  if (themeSel) {
    themeSel.value = savedTheme;
    themeSel.addEventListener('change', function () {
      applyTheme(themeSel.value);
      store('pv-theme', themeSel.value);
    });
  }
  if (paletteSel) {
    paletteSel.value = savedPalette;
    paletteSel.addEventListener('change', function () {
      applyPalette(paletteSel.value);
      store('pv-palette', paletteSel.value);
    });
  }
  applyTheme(savedTheme);
  applyPalette(savedPalette);

  // Language: remember the choice; on the first visit only, follow the saved or browser language
  var langSel = document.getElementById('lang-select');
  if (langSel) {
    langSel.addEventListener('change', function () {
      var opt = langSel.options[langSel.selectedIndex];
      store('pv-lang', opt.getAttribute('data-code'));
      try { sessionStorage.setItem('pv-manual', '1'); } catch (e) {}
      window.location.href = opt.value;
    });

    var current = root.getAttribute('data-page-lang');
    var browserHindi = (navigator.language || '').toLowerCase().indexOf('hi') === 0;
    var pref = load('pv-lang') || (browserHindi ? 'hi' : null);
    var manual = null;
    try { manual = sessionStorage.getItem('pv-manual'); } catch (e) {}
    if (pref && pref !== current && !manual) {
      var target = langSel.querySelector('option[data-code="' + pref + '"]');
      if (target) window.location.replace(target.value);
    }
  }

  // Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    nav.addEventListener('click', function (event) {
      if (event.target.tagName === 'A' && nav.classList.contains('is-open')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && nav.classList.contains('is-open')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  // Highlight the section currently in view
  var links = Array.prototype.slice.call(document.querySelectorAll('.site-nav a[href^="#"]'));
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

  // Offline support: register the service worker from the site root, whatever language page is open
  if ('serviceWorker' in navigator) {
    var src = document.querySelector('script[src$="script.js"]');
    var base = src ? new URL('.', src.src) : new URL('./', location.href);
    window.addEventListener('load', function () {
      navigator.serviceWorker.register(new URL('sw.js', base).href).catch(function () {});
    });
  }
})();
