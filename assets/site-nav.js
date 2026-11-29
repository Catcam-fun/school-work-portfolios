/* Shared side menu behaviour for index.html and every assignment page.
   - Homepage only: highlight the menu item for the section in view.
   - Phone: Menu button opens/closes the menu, locks page scroll, keeps Tab inside, Escape closes. */
(function () {
  var rail = document.getElementById('rail');
  var btn = document.querySelector('.menu-btn');
  var main = document.querySelector('main.content');
  if (!rail || !btn || !main) return;

  /* ---- homepage scroll highlight (only links that point at sections on this page) ---- */
  var links = Array.prototype.slice.call(rail.querySelectorAll('li a[href^="#"]'));
  var sections = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
  var pinned = -1;
  function setCurrent(i) {
    links.forEach(function (a, j) {
      if (j === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
  }
  function pinHash() {
    var i = links.map(function (a) { return a.getAttribute('href'); }).indexOf(location.hash);
    if (i >= 0) pinned = i;
  }
  function update() {
    if (pinned >= 0) { setCurrent(pinned); return; }
    var doc = document.documentElement;
    if (window.innerHeight + window.scrollY >= doc.scrollHeight - 4) { setCurrent(sections.length - 1); return; }
    var line = window.innerHeight * 0.35, idx = 0;
    sections.forEach(function (s, i) { if (s && s.getBoundingClientRect().top <= line) idx = i; });
    setCurrent(idx);
  }
  var queued = false;
  function onScroll() {
    if (queued) return;
    queued = true;
    requestAnimationFrame(function () { queued = false; update(); });
  }
  function unpin() { if (pinned >= 0) { pinned = -1; onScroll(); } }
  if (links.length) {
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    document.addEventListener('toggle', function (e) { if (!rail.contains(e.target)) onScroll(); }, true);
    ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function (ev) { window.addEventListener(ev, unpin, { passive: true }); });
    window.addEventListener('hashchange', function () { pinHash(); onScroll(); });
    pinHash();
    update();
  }

  /* ---- phone menu ---- */
  function setOpen(open) {
    rail.classList.toggle('open', open);
    document.documentElement.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    main.inert = open;
    if (open) {
      // bring the highlighted item into view inside the menu (long lists like Ethical Hacking)
      var cur = rail.querySelector('a[aria-current="page"]') || rail.querySelector('li a[aria-current]');
      if (cur) {
        var r = cur.getBoundingClientRect(), rr = rail.getBoundingClientRect();
        if (r.top < rr.top || r.bottom > rr.bottom) rail.scrollTop += r.top - rr.top - (rr.height - r.height) / 2;
      }
    }
  }
  function menuFocusables() {
    return [btn].concat(Array.prototype.filter.call(rail.querySelectorAll('a[href], summary'), function (el) { return el.offsetParent !== null; }));
  }
  btn.addEventListener('click', function () { setOpen(!rail.classList.contains('open')); });
  rail.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (!a) return;
    var i = links.indexOf(a);
    if (i >= 0) { pinned = i; setCurrent(i); }
    setOpen(false);
  });
  document.addEventListener('keydown', function (e) {
    if (!rail.classList.contains('open')) return;
    if (e.key === 'Escape') { setOpen(false); btn.focus(); return; }
    if (e.key !== 'Tab') return;
    var f = menuFocusables(), first = f[0], last = f[f.length - 1];
    var i = f.indexOf(document.activeElement);
    if (e.shiftKey && i <= 0) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && (i === -1 || i === f.length - 1)) { e.preventDefault(); first.focus(); }
  });
})();
