/* Under each maths trick: teach it back, then a short note from a grown-up.
   Sends to the site's "ideas" Google Form. No email is asked for. */
(function () {
  var URL_ = 'https://docs.google.com/forms/d/e/1FAIpQLScyQoZhM3Ca9tMmiCkP8fwCnEHvEhaSo7DPCYv-Fzab3Ra9jw/formResponse';
  [].forEach.call(document.querySelectorAll('.trick:not(#share)'), function (card, k) {
    var title = card.querySelector('h2').textContent, box = document.createElement('div');
    box.className = 'fb';
    box.innerHTML =
      '<p class="fb-teach">🎓 <b>Now you be the teacher!</b> Explain this trick to a grown-up in your own words.</p>' +
      '<form novalidate><fieldset><legend>Was that fun?</legend>' +
      ['😄 Loved it', '🙂 It was OK', '🤔 Tricky'].map(function (t) { return '<label class="fb-pick"><input type="radio" name="fun" value="' + t + '"> ' + t + '</label>'; }).join('') +
      '</fieldset><fieldset><legend>Was it useful?</legend><label class="fb-pick"><input type="radio" name="use" value="Yes"> Yes</label><label class="fb-pick"><input type="radio" name="use" value="Not yet"> Not yet</label></fieldset>' +
      '<p class="fb-note">Grown-ups, this part is for you. Writing is optional.</p>' +
      '<label for="fbn' + k + '">First name or nickname</label><input id="fbn' + k + '" name="who" maxlength="30" autocomplete="off">' +
      '<label for="fbt' + k + '">What did you think?</label><textarea id="fbt' + k + '" name="say" maxlength="500" rows="3"></textarea>' +
      '<label class="fb-ok"><input type="checkbox" name="share"> You may show my comment to other parents</label>' +
      '<p class="fb-note">Your note is stored with Google and read by us. No email needed. <a href="/privacy/">Privacy</a></p>' +
      '<button class="btn sun">Send</button><p class="fb-msg" aria-live="polite"></p></form>';
    card.appendChild(box);
    var form = box.querySelector('form'), msg = box.querySelector('.fb-msg');
    form.onsubmit = function (ev) {
      ev.preventDefault();
      var d = new FormData(form);
      if (!d.get('fun') && !d.get('say')) { msg.textContent = 'Pick a face or write a few words first.'; return; }
      var body = new URLSearchParams();
      body.set('entry.276787325', '[Feedback: ' + title + '] Fun: ' + (d.get('fun') || '-') + ' | Useful: ' + (d.get('use') || '-') +
        ' | May show: ' + (d.get('share') ? 'YES' : 'no') + ' | ' + (d.get('say') || ''));
      body.set('entry.1903444349', d.get('who') || '');
      var send = form.querySelector('button'); send.disabled = true;
      fetch(URL_, { method: 'POST', mode: 'no-cors', body: body }).then(function () {
        msg.textContent = '⭐ Thank you!'; if (window.hjTrack) window.hjTrack('feedback-sent');
      }, function () { send.disabled = false; msg.textContent = 'That did not send. Please try again.'; });
    };
  });
})();
