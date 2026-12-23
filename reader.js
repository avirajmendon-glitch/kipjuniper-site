/* Picture-book reader: "Read it to me" (narration + auto page turn) or "I'll read it" (silent, manual). */
(function () {
  var R = document.getElementById('reader'); if (!R) return;
  var pages = [].slice.call(R.querySelectorAll('.spage'));
  var playBtn = R.querySelector('[data-play]'), count = R.querySelector('.rcount'), dots = R.querySelector('.rdots');
  var modeBtns = [].slice.call(R.querySelectorAll('[data-mode]'));
  var au = new Audio(); au.preload = 'auto';
  var i = 0, mode = 'listen', playing = false, timer = null, started = false;
  var last = pages.length - 1;
  var track = function (n) { if (window.hjTrack) window.hjTrack(n); };

  pages.forEach(function (_, k) { var d = document.createElement('i'); dots.appendChild(d); });
  var dotEls = [].slice.call(dots.children);

  function src(k) {
    if (k === 0) return R.getAttribute('data-intro');
    if (k === last) return R.getAttribute('data-outro');
    return pages[k].getAttribute('data-a');
  }
  function show(k) {
    i = Math.max(0, Math.min(last, k));
    pages.forEach(function (p, n) { p.classList.toggle('on', n === i); p.setAttribute('aria-hidden', n === i ? 'false' : 'true'); });
    dotEls.forEach(function (d, n) { d.classList.toggle('on', n === i); });
    count.textContent = i === 0 ? 'Cover' : i === last ? 'The end' : 'Page ' + i + ' of ' + (last - 1);
    R.querySelector('[data-prev]').disabled = i === 0; R.querySelector('[data-next]').disabled = i === last;
    R.querySelector('[data-next]').textContent = i === 0 ? 'Open the book ▶' : 'Next page ▶';
    var nx = pages[i + 1] && pages[i + 1].querySelector('img'); if (nx) nx.loading = 'eager';
    if (i === last) track('story-finished: ' + document.body.getAttribute('data-book'));
  }
  function setPlaying(v) {
    playing = v; playBtn.textContent = v ? '❚❚' : '▶';
    playBtn.setAttribute('aria-label', v ? 'Pause' : 'Play'); R.classList.toggle('isplaying', v);
  }
  function speak() {
    clearTimeout(timer);
    if (mode !== 'listen' || !playing) return;
    au.src = src(i); au.currentTime = 0;
    var p = au.play(); if (p && p.catch) p.catch(function () { setPlaying(false); });
  }
  au.addEventListener('ended', function () {
    if (!playing || mode !== 'listen') return;
    if (i < last) timer = setTimeout(function () { show(i + 1); speak(); }, 1100);
    else setPlaying(false);
  });
  function go(k) { au.pause(); show(k); if (playing) speak(); }

  playBtn.addEventListener('click', function () {
    if (mode !== 'listen') { setMode('listen'); }
    if (playing) { setPlaying(false); au.pause(); clearTimeout(timer); return; }
    if (!started) { started = true; track('story-play: ' + document.body.getAttribute('data-book')); }
    setPlaying(true);
    if (au.src && !au.ended && au.currentTime > 0 && au.currentTime < au.duration) au.play(); else speak();
  });
  R.querySelector('[data-prev]').addEventListener('click', function () { go(i - 1); });
  R.querySelector('[data-next]').addEventListener('click', function () { go(i + 1); });
  R.querySelector(".rbook").addEventListener('click', function (ev) {
    if (ev.target.closest('a,button')) return;
    var r = this.getBoundingClientRect(); go(ev.clientX < r.left + r.width / 3 ? i - 1 : i + 1);
  });
  var again = R.querySelector('[data-again]');
  if (again) again.addEventListener('click', function (ev) { ev.stopPropagation(); go(0); });
  document.addEventListener('keydown', function (ev) {
    if (ev.target.closest('input,textarea')) return;
    if (ev.key === 'ArrowRight') go(i + 1); else if (ev.key === 'ArrowLeft') go(i - 1);
    else if (ev.key === ' ' && document.activeElement === document.body) { ev.preventDefault(); playBtn.click(); }
  });
  var x0 = null;
  R.addEventListener('touchstart', function (ev) { x0 = ev.touches[0].clientX; }, { passive: true });
  R.addEventListener('touchend', function (ev) {
    if (x0 === null) return; var dx = ev.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) go(dx < 0 ? i + 1 : i - 1);
  });

  function setMode(m) {
    mode = m; R.classList.toggle('selfmode', m === 'self');
    modeBtns.forEach(function (b) { var on = b.getAttribute('data-mode') === m; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    if (m === 'self') { setPlaying(false); au.pause(); clearTimeout(timer); track('story-self-read: ' + document.body.getAttribute('data-book')); }
  }
  modeBtns.forEach(function (b) { b.addEventListener('click', function () { setMode(b.getAttribute('data-mode')); }); });
  var hasAudio = pages.some(function (p, k) { return !!src(k); });
  if (!hasAudio) {
    var lb = R.querySelector('[data-mode="listen"]'); lb.disabled = true; lb.textContent = '🔊 Narration coming soon';
    setMode('self'); playBtn.hidden = true;
  }
  show(0);
})();
