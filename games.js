/* Two tap games: count the dinosaurs (ages 2-4) and friends of 10 (ages 5+). */
(function () {
  var box = document.getElementById('tapgame'); if (!box) return;
  var q = box.querySelector('.tg-q'), a = box.querySelector('.tg-a'), msg = box.querySelector('.tg-msg'), stars = 0;
  var rnd = function (n) { return 1 + Math.floor(Math.random() * n); };
  function round() {
    var count = box.getAttribute('data-game') === 'count';
    var n = rnd(count ? 5 : 9), right = count ? n : 10 - n, opts = [right], max = count ? 5 : 9;
    while (opts.length < 3) { var o = rnd(max); if (opts.indexOf(o) < 0) opts.push(o); }
    opts.sort(function () { return Math.random() - .5; });
    q.textContent = count ? new Array(n + 1).join('🦕') : n + ' + ? = 10';
    q.setAttribute('aria-label', count ? n + ' dinosaurs. How many?' : n + ' plus what makes 10?');
    a.innerHTML = '';
    opts.forEach(function (o) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = o;
      b.onclick = function () {
        if (o !== right) { msg.textContent = 'Nearly! Try again.'; b.disabled = true; return; }
        stars++; msg.textContent = '⭐ Yes! Stars: ' + stars;
        Array.prototype.forEach.call(a.children, function (c) { c.disabled = true; });
        if (window.hjTrack && stars === 5) window.hjTrack('game-5-stars: ' + box.getAttribute('data-game'));
        setTimeout(round, 900);
      };
      a.appendChild(b);
    });
  }
  round();
})();
