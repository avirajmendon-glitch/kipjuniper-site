"""Vedic maths tricks for parents. build.py calls page_body()."""
from urllib.parse import quote

# (name, age, idea, worked example, why it works, [(question, answer)])
TRICKS = [
    ('Friends of 10', 'from age 5',
     'Every number from 1 to 9 has a friend that makes 10. Learn the pairs as a game first: the later tricks all use them.',
     '7 and 3 are friends. So 8 + 7 + 2 is easy: 8 and 2 make 10, plus 7 is 17.',
     'Making tens first means less to hold in your head.',
     [('6 + 9 + 4', '19 (6 and 4 make 10)'), ('5 + 3 + 5 + 7', '20')]),
    ('Take away from 100 or 1000', 'from age 7',
     'All from 9 and the last from 10: take each digit from 9, except the last one, which you take from 10.',
     '1000 − 457: 9−4 = 5, 9−5 = 4, 10−7 = 3. The answer is 543.',
     '1000 is the same as 999 + 1, so you never need to borrow. If the number ends in 0, apply the rule up to its last non-zero digit and keep the 0.',
     [('100 − 68', '32'), ('1000 − 284', '716')]),
    ('Times 11', 'from age 8',
     'Split the two digits apart and put their sum in the middle.',
     '23 × 11: write 2, then 2+3 = 5, then 3. The answer is 253. If the sum is 10 or more, carry the 1: 57 × 11 = 627.',
     '23 × 11 is 230 + 23, so the middle column is 2 + 3.',
     [('35 × 11', '385'), ('68 × 11', '748')]),
    ('Squaring numbers that end in 5', 'from age 8',
     'Multiply the first digit by the next number up, then write 25 after it.',
     '35 × 35: 3 × 4 = 12, then 25. The answer is 1225.',
     'It is a neat pattern from (10a + 5)² = 100a(a + 1) + 25.',
     [('25 × 25', '625'), ('75 × 75', '5625')]),
    ('Big times tables near 10', 'from age 8',
     'See how far each number is below 10. Take one gap from the other number, then multiply the two gaps.',
     '8 × 7: the gaps are 2 and 3. 8 − 3 = 5 (the tens). 2 × 3 = 6 (the ones). The answer is 56.',
     'If the gaps multiply to 10 or more, carry: 6 × 6 gives 2 tens and 16 ones, which is 36.',
     [('9 × 6', '54'), ('7 × 7', '49')]),
]


TICKET = ('<section class="trick" id="ticket"><p class="page-age">from age 8 · knows times tables up to 9</p><h2>The ticket trick: times tables from 11 to 19</h2>'
          '<p>👇 Watch the video first, then try it yourself below.</p>'
          '<video controls playsinline preload="none" poster="/videos/ticket-trick.jpg" width="720" height="720" aria-label="Video: the ticket trick for times tables from 11 to 19"><source src="/videos/ticket-trick.mp4" type="video/mp4"></video>'
          '<p>👇 Tap <b>Show next step</b> to work it through together, or type the answer and check it.</p><p class="tk-sum" aria-live="polite">12 × 13</p>'
          '<div class="cta"><button type="button" class="btn sun" data-step>Show next step ▶</button><button type="button" class="btn line" data-new>New sum</button></div>'
          '<ol class="tk-steps" aria-live="polite"></ol><form><label for="tk-guess">Your answer</label> <input id="tk-guess" inputmode="numeric" autocomplete="off"> <button class="btn line">Check</button></form>'
          '<p class="tk-msg" aria-live="polite"></p></section>')


NINES = ('<section class="trick" id="nines"><p class="page-age">from age 6</p><h2>The 9 times finger trick</h2>'
         '<p>👇 Press play and copy along with your own hands.</p>'
         '<video controls playsinline preload="none" poster="/videos/nines.jpg" width="720" height="720" aria-label="Video: the 9 times finger trick"><source src="/videos/nines.mp4" type="video/mp4"></video>'
         '<p>Hold up ten fingers and count from the left. For 4 × 9, bend finger number 4. The fingers before it are the tens (3) and the fingers after it are the ones (6): 36.</p>'
         '<p><b>You are the teacher now:</b> show a grown-up how to do 8 × 9.</p>'
         '<details><summary>8 × 9 = ?</summary><p>72 (bend finger 8: 7 before, 2 after)</p></details></section>')


# trick name -> video in videos/ (only ones that have been checked and approved)
CLIPS = {'Friends of 10': 'friends-of-10', 'Take away from 100 or 1000': 'take-from-1000',
         'Times 11': 'times-11', 'Squaring numbers that end in 5': 'squares-of-5', 'Big times tables near 10': 'near-10'}


# trick name -> practice sheets in free/maths/
SHEETS = {'Friends of 10': 'friends-of-10', 'Take away from 100 or 1000': 'take-from-100-and-1000', 'Times 11': 'times-11',
          'Squaring numbers that end in 5': 'squares-ending-in-5', 'Big times tables near 10': 'times-tables-near-10'}


def sheets(f, label='Print the practice sheets (PDF)'):
    return f'<p><a class="btn line" href="/free/maths/{f}.pdf" target="_blank" rel="noopener">🖨️ {label}</a></p>'


SHARE_TEXT = ('Hi! Here are some free maths trick practice sheets for kids, with short videos showing how each trick works. '
              'Print them and have a go together: https://kipjuniper.com/vedic-maths-for-kids/ From Hazel & Jasper Books. Feel free to pass it on!')


def share():
    t = quote(SHARE_TEXT)
    return ('<section class="trick" id="share"><h2>Share with friends and family</h2>'
            '<p>We\'ve made free maths trick practice sheets for kids, with short videos showing how each trick works. '
            'Print them, have a go together and pass it on!</p>'
            f'<p><a class="btn sun" href="https://wa.me/?text={t}" target="_blank" rel="noopener">Share on WhatsApp</a> '
            f'<a class="btn line" href="mailto:?subject={quote("Free maths practice sheets for kids")}&amp;body={t}">Share by email</a></p></section>')


def clip(e, name):
    v = CLIPS.get(name)
    if not v:
        return ''
    return (f'<video controls playsinline preload="none" poster="/videos/{v}.jpg" width="720" height="720" '
            f'aria-label="Video: {e(name)}"><source src="/videos/{v}.mp4" type="video/mp4"></video>')


def page_body(e, reviews=()):
    cards = ''
    for name, age, idea, example, why, tries in TRICKS:
        qs = ''.join(f'<details><summary>{e(q)} = ?</summary><p>{e(a)}</p></details>' for q, a in tries)
        cards += (f'<section class="trick"><p class="page-age">{e(age)}</p><h2>{e(name)}</h2>{clip(e, name)}<p>{e(idea)}</p>'
                  f'<p class="ex">{e(example)}</p><p><b>Why it works:</b> {e(why)}</p>'
                  f'<p><b>Try together</b> (tap to check):</p>{qs}{sheets(SHEETS[name])}</section>')
    return ('<div class="prose"><h1>Mental maths tricks for mums and dads</h1>'
            '<p>Easy mental-maths shortcuts from Vedic maths that you can try with your child in five minutes. '
            '👇 Read one trick, work the example together, then tap a sum to check the answer.</p>'
            '<p><b>Good to know:</b> Vedic maths is a set of shortcuts popularised by Bharati Krishna Tirtha in a book published in 1965. '
            'They add to what children learn at school and do not replace understanding how numbers work. '
            'Ages are a rough guide: go at your child\'s pace and stop while it is still fun.</p>'
            + sheets('all-maths-tricks', 'Print all the practice sheets, free (PDF)') + '</div>' + share()
            + NINES.replace('</section>', sheets('nine-times-fingers') + '</section>')
            + TICKET.replace('</section>', sheets('ticket-trick-11-to-19') + '</section>') + cards
            + (('<section class="trick"><h2>What other parents say</h2>' + ''.join(f'<blockquote>{e(r["text"])}<cite>{e(r["name"])}</cite></blockquote>' for r in reviews) + '</section>') if reviews else ''))
