/* Four dino puzzles, easy to hard: memory match, maze, word search, sliding picture. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var track = function (n) { if (window.hjTrack) window.hjTrack(n); };
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function win(box, msg, again) {
    var w = $('.pwin', box); w.innerHTML = '<b>' + msg + '</b> <button type="button" class="btn sun">Play again</button>';
    w.hidden = false; $('button', w).onclick = function () { w.hidden = true; again(); };
    track('puzzle-solved: ' + box.id);
  }

  /* ---- Level 1: memory match ---- */
  var M = $('#pz-memory');
  if (M) {
    var pics = ['/c/real.jpg', '/c/cozy.jpg', '/c/trex.jpg', '/c/sea.jpg', '/c/sky.jpg', '/c/bold.jpg'];
    var mgrid = $('.mgrid', M), msize = $('[data-size]', M);
    function mstart() {
      var n = +(M.getAttribute('data-pairs') || 3), set = shuffle(pics.slice()).slice(0, n);
      var cards = shuffle(set.concat(set)), open = [], found = 0, moves = 0, lock = false;
      mgrid.innerHTML = ''; mgrid.style.gridTemplateColumns = 'repeat(' + (n > 3 ? 4 : 3) + ',1fr)';
      $('.pinfo', M).textContent = 'Find the matching pairs.';
      cards.forEach(function (src) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'mcard'; b.setAttribute('aria-label', 'Hidden card');
        b.innerHTML = '<span class="mback">?</span><img src="' + src + '" alt="" loading="lazy">';
        b.onclick = function () {
          if (lock || b.classList.contains('up')) return;
          b.classList.add('up'); open.push(b);
          if (open.length === 2) {
            moves++; lock = true;
            var ok = open[0].querySelector('img').src === open[1].querySelector('img').src;
            setTimeout(function () {
              if (ok) { open.forEach(function (c) { c.classList.add('done'); }); found++; }
              else open.forEach(function (c) { c.classList.remove('up'); });
              open = []; lock = false;
              $('.pinfo', M).textContent = found + ' of ' + n + ' pairs found · ' + moves + ' tries';
              if (found === n) win(M, 'You found them all in ' + moves + ' tries!', mstart);
            }, ok ? 350 : 900);
          }
        };
        mgrid.appendChild(b);
      });
    }
    if (msize) msize.onclick = function () { var n = M.getAttribute('data-pairs') === '3' ? 6 : 3; M.setAttribute('data-pairs', n); msize.textContent = n === 3 ? 'Make it harder (6 pairs)' : 'Make it easier (3 pairs)'; mstart(); };
    mstart();
  }

  /* ---- Level 2: maze ---- */
  var Z = $('#pz-maze');
  if (Z) {
    var zc = $('canvas', Z), zx = zc.getContext('2d'), N = 9, cell, walls, pos, goal, trail;
    function zgen() {
      walls = []; for (var y = 0; y < N; y++) { walls.push([]); for (var x = 0; x < N; x++) walls[y].push({ n: 1, e: 1, s: 1, w: 1, v: 0 }); }
      var st = [[0, 0]]; walls[0][0].v = 1;
      while (st.length) {
        var c = st[st.length - 1], x = c[0], y = c[1], nb = [];
        [[0, -1, 'n', 's'], [1, 0, 'e', 'w'], [0, 1, 's', 'n'], [-1, 0, 'w', 'e']].forEach(function (d) {
          var nx = x + d[0], ny = y + d[1]; if (nx >= 0 && ny >= 0 && nx < N && ny < N && !walls[ny][nx].v) nb.push([nx, ny, d[2], d[3]]);
        });
        if (!nb.length) { st.pop(); continue; }
        var p = nb[Math.floor(Math.random() * nb.length)];
        walls[y][x][p[2]] = 0; walls[p[1]][p[0]][p[3]] = 0; walls[p[1]][p[0]].v = 1; st.push([p[0], p[1]]);
      }
      pos = [0, 0]; goal = [N - 1, N - 1]; trail = [[0, 0]]; zdraw();
      $('.pinfo', Z).textContent = 'Use the arrow buttons, your keyboard arrows, or tap a square next to the dinosaur.';
    }
    function zdraw() {
      var W = zc.width; cell = W / N; zx.clearRect(0, 0, W, W);
      zx.fillStyle = '#FBF6EA'; zx.fillRect(0, 0, W, W);
      zx.fillStyle = 'rgba(92,194,126,.35)'; trail.forEach(function (t) { zx.fillRect(t[0] * cell + 4, t[1] * cell + 4, cell - 8, cell - 8); });
      zx.strokeStyle = '#2A2320'; zx.lineWidth = 4; zx.lineCap = 'round'; zx.beginPath();
      for (var y = 0; y < N; y++) for (var x = 0; x < N; x++) {
        var w = walls[y][x], X = x * cell, Y = y * cell;
        if (w.n) { zx.moveTo(X, Y); zx.lineTo(X + cell, Y); } if (w.w) { zx.moveTo(X, Y); zx.lineTo(X, Y + cell); }
        if (y === N - 1 && w.s) { zx.moveTo(X, Y + cell); zx.lineTo(X + cell, Y + cell); } if (x === N - 1 && w.e) { zx.moveTo(X + cell, Y); zx.lineTo(X + cell, Y + cell); }
      }
      zx.stroke();
      zx.font = (cell * .7) + 'px serif'; zx.textAlign = 'center'; zx.textBaseline = 'middle';
      zx.fillText('🥚', goal[0] * cell + cell / 2, goal[1] * cell + cell / 2 + 2);
      zx.fillText('🦕', pos[0] * cell + cell / 2, pos[1] * cell + cell / 2 + 2);
    }
    function zmove(dx, dy) {
      var w = walls[pos[1]][pos[0]], d = dx === 1 ? 'e' : dx === -1 ? 'w' : dy === 1 ? 's' : 'n';
      if (w[d]) return; pos = [pos[0] + dx, pos[1] + dy]; trail.push(pos.slice()); zdraw();
      if (pos[0] === goal[0] && pos[1] === goal[1]) win(Z, 'The baby dino found its egg!', zgen);
    }
    [].forEach.call(Z.querySelectorAll('[data-dir]'), function (b) { b.onclick = function () { var d = b.getAttribute('data-dir').split(','); zmove(+d[0], +d[1]); }; });
    zc.addEventListener('click', function (ev) {
      var r = zc.getBoundingClientRect(), x = Math.floor((ev.clientX - r.left) / r.width * N), y = Math.floor((ev.clientY - r.top) / r.height * N);
      var dx = x - pos[0], dy = y - pos[1]; if (Math.abs(dx) + Math.abs(dy) === 1) zmove(dx, dy);
    });
    Z.addEventListener('keydown', function (ev) {
      var k = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[ev.key];
      if (k) { ev.preventDefault(); zmove(k[0], k[1]); }
    });
    $('[data-new]', Z).onclick = zgen; zgen();
  }

  /* ---- Level 3: word search ---- */
  var S = $('#pz-words');
  if (S) {
    var LIST = ['FOSSIL', 'TREX', 'EGG', 'FERN', 'BONES', 'CLAW', 'HORN', 'NEST', 'TAIL', 'DIG'];
    var G = 9, grid, placed, first = null, foundW;
    function sgen() {
      var words = shuffle(LIST.slice()).slice(0, 6);
      grid = []; for (var i = 0; i < G * G; i++) grid.push('');
      placed = []; foundW = 0; first = null;
      var dirs = [[1, 0], [0, 1], [1, 1]];
      words.forEach(function (wd) {
        for (var t = 0; t < 200; t++) {
          var d = dirs[Math.floor(Math.random() * dirs.length)], x = Math.floor(Math.random() * G), y = Math.floor(Math.random() * G);
          var ex = x + d[0] * (wd.length - 1), ey = y + d[1] * (wd.length - 1); if (ex >= G || ey >= G) continue;
          var ok = true; for (var k = 0; k < wd.length; k++) { var c = grid[(y + d[1] * k) * G + x + d[0] * k]; if (c && c !== wd[k]) { ok = false; break; } }
          if (!ok) continue;
          var cells = []; for (k = 0; k < wd.length; k++) { var id = (y + d[1] * k) * G + x + d[0] * k; grid[id] = wd[k]; cells.push(id); }
          placed.push({ w: wd, cells: cells, f: false }); break;
        }
      });
      var AB = 'ABCDEFGHIJKLMNOPRSTUVWY'; grid = grid.map(function (c) { return c || AB[Math.floor(Math.random() * AB.length)]; });
      var g = $('.wsgrid', S); g.innerHTML = ''; g.style.gridTemplateColumns = 'repeat(' + G + ',1fr)';
      grid.forEach(function (c, id) { var b = document.createElement('button'); b.type = 'button'; b.textContent = c; b.setAttribute('data-id', id); b.onclick = function () { pick(id, b); }; g.appendChild(b); });
      $('.wlist', S).innerHTML = placed.map(function (p) { return '<li data-w="' + p.w + '">' + p.w + '</li>'; }).join('');
      $('.pinfo', S).textContent = 'Tap the first letter of a word, then its last letter.';
    }
    function pick(id, b) {
      if (first === null) { first = id; b.classList.add('sel'); return; }
      var a = first; first = null; [].forEach.call(S.querySelectorAll('.wsgrid .sel'), function (x) { x.classList.remove('sel'); });
      placed.forEach(function (p) {
        if (p.f) return; var s = p.cells[0], e = p.cells[p.cells.length - 1];
        if ((a === s && id === e) || (a === e && id === s)) {
          p.f = true; foundW++;
          p.cells.forEach(function (c) { S.querySelector('[data-id="' + c + '"]').classList.add('got'); });
          S.querySelector('[data-w="' + p.w + '"]').classList.add('got');
          if (foundW === placed.length) win(S, 'You found every word, fossil hunter!', sgen);
        }
      });
    }
    $('[data-new]', S).onclick = sgen; sgen();
  }

  /* ---- Level 4: sliding picture ---- */
  var P = $('#pz-slide');
  if (P) {
    var board = $('.sboard', P), img = P.getAttribute('data-img'), K = 3, tiles, movesP = 0;
    function draw() {
      board.innerHTML = '';
      tiles.forEach(function (t, i) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'tile' + (t === K * K - 1 ? ' blank' : ''); b.setAttribute('aria-label', t === K * K - 1 ? 'Empty space' : 'Tile ' + (t + 1));
        if (t !== K * K - 1) { b.style.backgroundImage = 'url(' + img + ')'; b.style.backgroundSize = (K * 100) + '% ' + (K * 100) + '%'; b.style.backgroundPosition = (t % K) * 50 + '% ' + Math.floor(t / K) * 50 + '%'; b.setAttribute('aria-label', 'Piece ' + (t + 1)); }
        b.onclick = function () { slide(i); }; board.appendChild(b);
      });
    }
    function slide(i) {
      var e = tiles.indexOf(K * K - 1), r = Math.floor(i / K), c = i % K, er = Math.floor(e / K), ec = e % K;
      if (Math.abs(r - er) + Math.abs(c - ec) !== 1) return;
      tiles[e] = tiles[i]; tiles[i] = K * K - 1; movesP++; draw();
      $('.pinfo', P).textContent = movesP + ' moves';
      if (tiles.every(function (t, k) { return t === k; })) win(P, 'Picture fixed in ' + movesP + ' moves!', pstart);
    }
    function pstart() {
      tiles = []; for (var i = 0; i < K * K; i++) tiles.push(i);
      var e = K * K - 1, prev = -1;
      for (var s = 0; s < 120; s++) {
        var r = Math.floor(e / K), c = e % K, opts = [];
        if (r > 0) opts.push(e - K); if (r < K - 1) opts.push(e + K); if (c > 0) opts.push(e - 1); if (c < K - 1) opts.push(e + 1);
        opts = opts.filter(function (o) { return o !== prev; }); var o = opts[Math.floor(Math.random() * opts.length)];
        tiles[e] = tiles[o]; tiles[o] = K * K - 1; prev = e; e = o;
      }
      movesP = 0; draw(); $('.pinfo', P).textContent = 'Tap a piece next to the gap to slide it.';
    }
    $('[data-new]', P).onclick = pstart; pstart();
  }
})();
