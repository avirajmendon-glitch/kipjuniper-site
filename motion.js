/* Small page movements. Everything still works without this file, and it stays off for people who ask for less motion. */
(function () {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var each = function (s, f) { Array.prototype.forEach.call(document.querySelectorAll(s), f); };

  // 1. growing card: the card you tap opens into the next page (browsers with view transitions)
  document.addEventListener('click', function (e) {
    var card = e.target.closest && e.target.closest('a.tdoor, a.bcard, a.scard, a.book');
    var main = document.querySelector('main');
    if (!card || !main || e.ctrlKey || e.metaKey || e.shiftKey) return;
    main.style.viewTransitionName = 'none';
    card.style.viewTransitionName = 'page';
  });
  addEventListener('pageshow', function () {
    each('a.tdoor, a.bcard, a.scard, a.book, main', function (n) { n.style.viewTransitionName = ''; });
  });

  // 2. shrinking headline: the big home headline moves up into a small menu bar
  var h1 = document.querySelector('.hero h1');
  if (h1 && 'IntersectionObserver' in window) {
    var bar = document.createElement('div');
    bar.className = 'minibar'; bar.setAttribute('aria-hidden', 'true');
    bar.innerHTML = '<b></b><span></span>';
    bar.querySelector('b').textContent = h1.textContent.replace(/\s+/g, ' ').trim();
    each('.hero nav a', function (a) { var c = a.cloneNode(true); c.tabIndex = -1; bar.querySelector('span').appendChild(c); });
    document.body.appendChild(bar);
    new IntersectionObserver(function (en) { bar.classList.toggle('on', !en[0].isIntersecting && en[0].boundingClientRect.top < 0); }).observe(h1);
  }

  // 4. button to tick: after a download or a sent note
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a.btn[href$=".pdf"]');
    if (a) { a.classList.add('ticked'); setTimeout(function () { a.classList.remove('ticked'); }, 1600); }
  });

  // 4 and 6. watch the little message lines: thank-you makes a tick, a wrong answer gives one soft shake
  each('.tg-msg, .tk-msg, .fb-msg', function (msg) {
    new MutationObserver(function () {
      var box = msg.closest('#tapgame, #ticket, form'), t = msg.textContent;
      if (!box) return;
      if (/Thank you/.test(t)) { var b = box.querySelector('button.btn'); if (b) b.classList.add('ticked'); return; }
      if (/^(Nearly|Pick|Type)/.test(t)) { box.classList.remove('shake'); void box.offsetWidth; box.classList.add('shake'); }
    }).observe(msg, { childList: true, characterData: true, subtree: true });
  });

  // 8. grey shapes hold the space until a picture arrives
  each('img[loading="lazy"]', function (img) {
    if (img.complete) return;
    img.classList.add('loading');
    var done = function () { img.classList.remove('loading'); };
    img.addEventListener('load', done); img.addEventListener('error', done);
  });
})();
