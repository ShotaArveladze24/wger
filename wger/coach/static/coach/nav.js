// On wger's own exercise pages, offer the coach's YouTube videos for that exercise.
(function () {
  const lang = (document.documentElement.lang || 'en').slice(0, 2);
  let shown = null;
  function update() {
    const m = location.pathname.match(/^\/([a-z]{2}(?:-[a-z]+)?)\/exercise\/(\d+)\/view/);
    if (shown && (!m || shown.dataset.id !== m[2])) { shown.remove(); shown = null; }
    if (!m || shown) return;
    const a = document.createElement('a');
    a.href = `/${m[1]}/coach/exercise/${m[2]}/`;
    a.dataset.id = m[2];
    a.textContent = lang === 'it' ? '▶ Video YouTube' : '▶ YouTube videos';
    a.style.cssText = 'position:fixed;right:16px;bottom:72px;z-index:1050;padding:10px 16px;border-radius:999px;' +
      'background:#c4302b;color:#fff;font-weight:600;text-decoration:none;box-shadow:0 4px 12px rgba(0,0,0,.25)';
    document.body.appendChild(a);
    shown = a;
  }
  // wger's exercise pages are a single-page app: watch for address changes
  const push = history.pushState;
  history.pushState = function () { push.apply(this, arguments); setTimeout(update, 0); };
  window.addEventListener('popstate', update);
  document.addEventListener('DOMContentLoaded', update);
  setInterval(update, 1500);
})();
