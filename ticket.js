/* Teen times tables, one step at a time. (10+x)(10+y) = 10(10+x+y) + xy */
(function () {
  var box = document.getElementById('ticket'); if (!box) return;
  var $ = function (s) { return box.querySelector(s); };
  var a = 12, b = 13, step = 0, list = $('.tk-steps'), sum = $('.tk-sum'), next = $('[data-step]'), input = $('#tk-guess'), msg = $('.tk-msg');
  function lines() {
    var x = a - 10, y = b - 10, left = a + y, right = x * y, carry = Math.floor(right / 10), out = [
      'Give each number a ticket: how far past 10? ' + a + ' gets +' + x + ', ' + b + ' gets +' + y + '.',
      'Left box: add one number to the other ticket. ' + a + ' + ' + y + ' = ' + left + '.',
      'Right box: multiply the two tickets. ' + x + ' × ' + y + ' = ' + right + '.'];
    if (carry) out.push('The right box holds only one digit. Move the ' + carry + ' across: ' + left + ' + ' + carry + ' = ' + (left + carry) + ', and keep the ' + (right % 10) + '.');
    out.push('Put the boxes side by side: ' + a + ' × ' + b + ' = ' + (a * b) + ' 🎉');
    return out;
  }
  function fresh(first) {
    if (!first) { a = 11 + Math.floor(Math.random() * 9); b = 11 + Math.floor(Math.random() * 9); }
    step = 0; sum.textContent = a + ' × ' + b; list.innerHTML = ''; msg.textContent = ''; input.value = ''; next.disabled = false;
  }
  next.onclick = function () {
    var all = lines(), li = document.createElement('li'); li.textContent = all[step++]; list.appendChild(li);
    if (step >= all.length) next.disabled = true;
  };
  $('[data-new]').onclick = function () { fresh(false); };
  $('form').onsubmit = function (ev) {
    ev.preventDefault();
    if (!input.value.trim()) { msg.textContent = 'Type your answer first.'; return; }
    msg.textContent = Number(input.value) === a * b ? '⭐ Yes! ' + a + ' × ' + b + ' = ' + (a * b) : 'Nearly! Tap "Show next step" for a hint.';
  };
  fresh(true);
})();
