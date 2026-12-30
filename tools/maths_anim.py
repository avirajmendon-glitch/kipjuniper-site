"""Animated maths-trick videos over Flow pictures (tools/hands/bg-<video>.jpg), timed to the narration in
tools/narration/<video>/. Writes videos/<video>.mp4 and .jpg. Needs Pillow, soundfile, ffmpeg.
Run:  python tools/maths_anim.py [video ...]"""
import os, subprocess, sys, tempfile
import soundfile as sf
from PIL import Image, ImageDraw
from videos import ROOT, font
from ticket_anim import W, FPS, SUN, CREAM, INK, BLUE, PINK, GREEN, ease, text, pop, badge, caption, line, ff

PANEL = (16, 34, 70)


def bubble(d, x, y, s, colour, r=52, ink=INK):
    if r < 4:
        return
    d.ellipse((x - r, y - r, x + r, y + r), fill=colour, outline=CREAM, width=4)
    text(d, x, y, str(s), r * (1.15 if len(str(s)) < 2 else 0.95), ink)


def born(d, x, y, s, colour, t, at, r=52):
    bubble(d, x, y, s, colour, int(r * ease(t, at)))


def glide(a, b, t, at, dur=0.8):
    p = ease(t, at, dur)
    return a + (b - a) * p


def frame_box(d, box, colour):
    d.rounded_rectangle(box, 30, outline=colour, width=7)


# ---------- friends of 10 ----------
def f0(d, t):
    badge(d, 'FRIENDS OF 10', SUN)
    pop(d, W / 2, 170, 'Number', 76, CREAM, t, 0.9)
    pop(d, W / 2, 252, 'best friends!', 76, SUN, t, 1.8)
    for n in range(1, 10):
        x, y = (120 + (n - 1) * 120, 355) if n <= 5 else (180 + (n - 6) * 120, 465)
        born(d, x, y, n, BLUE if n % 2 else PINK, t, 4.3 + n * 0.33, 46)
    pop(d, W / 2, 575, 'Together they make 10', 46, GREEN, t, 8.5)
    caption(d, 'Every number from 1 to 9 has a friend')


def f1(d, t):
    badge(d, 'MEET THE FRIENDS', BLUE)
    for i, (a, b, at, bt) in enumerate(((7, 3, 0.5, 2.0), (6, 4, 3.6, 4.6), (5, 5, 6.4, 7.9))):
        y = 165 + i * 165
        if t >= at:
            bubble(d, glide(-60, 190, t, at), y, a, BLUE, 60)
        if t >= bt:
            bubble(d, glide(W + 60, 340, t, bt), y, b, PINK, 60)
        if t > bt + 0.7:
            text(d, 265, y, '+', 46, CREAM)
            pop(d, 505, y, '= 10', 80, SUN, t, bt + 0.7)
    caption(d, 'Friends add up to 10', SUN)


def f2(d, t):
    badge(d, 'HUG THE FRIENDS FIRST', PINK)
    swap = 4.6
    two, seven = glide(530, 360, t, swap), glide(360, 530, t, swap)
    born(d, 190, 210, 8, BLUE if t < swap else GREEN, t, 1.1, 66)
    born(d, seven, 210, 7, SUN, t, 2.2, 66)
    born(d, two, 210, 2, PINK if t < swap else GREEN, t, 3.1, 66)
    if t > 3.1:
        text(d, 275, 210, '+', 56, CREAM)
        text(d, 445, 210, '+', 56, CREAM)
    if t > swap + 0.8:
        frame_box(d, (105, 128, 445, 292), GREEN)
    pop(d, W / 2, 370, '8 + 2 = 10', 82, GREEN, t, 6.4)
    if t > 7.7:
        born(d, W / 2, 500, 10, SUN, t, 7.7, 75)
    caption(d, 'Look for a pair that makes 10')


def f3(d, t):
    badge(d, 'NOW IT IS EASY', GREEN)
    born(d, 210, 250, 10, GREEN, t, -1, 82)
    text(d, 360, 250, '+', 72, CREAM)
    born(d, 510, 250, 7, SUN, t, 0.2, 82)
    pop(d, W / 2, 455, '= 17', 170, SUN, t, 2.4)
    caption(d, '8 + 7 + 2 = 17', SUN)


def f4(d, t):
    badge(d, 'YOUR TURN', SUN)
    pop(d, W / 2, 170, 'Be the teacher!', 70, CREAM, t, 0.4)
    born(d, 215, 340, 9, BLUE, t, 3.6, 90)
    born(d, 505, 340, '?', PINK, t, 5.2, 90)
    if t > 5.2:
        text(d, 360, 340, '+', 72, CREAM)
    pop(d, W / 2, 500, '= 10', 100, SUN, t, 5.8)
    pop(d, W / 2, 590, "Who is 9's best friend?", 44, GREEN, t, 6.4)
    caption(d, 'Tell a grown-up', SUN)


# ---------- take away from 1000 ----------
COLS = (190, 360, 530)


def coin(d, x, y, s, t, at, r=66):
    born(d, x, y, s, SUN, t, at, r)


def k0(d, t):
    badge(d, 'THE MAGIC TAKE-AWAY', SUN)
    pop(d, W / 2, 190, '1000 − ?', 110, CREAM, t, 0.4)
    pop(d, W / 2, 300, 'No borrowing!', 56, GREEN, t, 2.8)
    pop(d, W / 2, 430, 'All from 9', 90, SUN, t, 4.6)
    pop(d, W / 2, 545, 'last from 10', 90, PINK, t, 6.2)
    caption(d, 'One rule, no borrowing')


def digits(d, t, at):
    pop(d, W / 2, 140, '1000 − 457', 84, CREAM, t, at)
    for i, n in enumerate((4, 5, 7)):
        born(d, COLS[i], 255, n, BLUE if i < 2 else PINK, t, at + 1.2 + i * 0.3, 50)


def k1(d, t):
    badge(d, 'ALL FROM 9', SUN)
    digits(d, t, 1.1)
    for x, n, at, res in ((COLS[0], 4, 4.8, 7.1), (COLS[1], 5, 8.0, 9.9)):
        if t > at:
            frame_box(d, (x - 74, 188, x + 74, 540), SUN)
        pop(d, x, 365, f'9 − {n}', 46, CREAM, t, at)
        coin(d, x, 465, 9 - n, t, res)
    caption(d, 'Take each digit from 9')


def k2(d, t):
    badge(d, 'LAST FROM 10', PINK)
    digits(d, t, -3)
    coin(d, COLS[0], 465, 5, t, -1)
    coin(d, COLS[1], 465, 4, t, -1)
    if t > 0.6:
        frame_box(d, (COLS[2] - 74, 188, COLS[2] + 74, 540), PINK)
    pop(d, COLS[2], 365, '10 − 7', 42, PINK, t, 3.1)
    coin(d, COLS[2], 465, 3, t, 4.9)
    pop(d, W / 2, 590, 'The last digit is special', 36, CREAM, t, 0.8)
    caption(d, 'Take the last digit from 10', PINK)


def k3(d, t):
    badge(d, 'PUT THEM TOGETHER', GREEN)
    pop(d, W / 2, 160, '1000 − 457', 84, CREAM, t, -1)
    for x, to, n, at in ((COLS[0], 260, 5, 0.1), (COLS[1], 360, 4, 1.5), (COLS[2], 460, 3, 3.4)):
        if t < 5.2:
            coin(d, x, 340, n, t, at)
        else:
            bubble(d, glide(x, to, t, 5.2, 0.6), 340, n, SUN, 50)
    pop(d, W / 2, 505, '= 543', 140, SUN, t, 5.5)
    caption(d, '1000 − 457 = 543', SUN)


def k4(d, t):
    badge(d, 'YOUR TURN', SUN)
    pop(d, W / 2, 175, 'Be the teacher!', 70, CREAM, t, 0.5)
    pop(d, W / 2, 310, '1000 − 284', 100, SUN, t, 4.2)
    for i, x in enumerate(COLS):
        born(d, x, 460, '?', PINK if i == 2 else BLUE, t, 5.0 + i * 0.4, 62)
    pop(d, W / 2, 580, 'All from 9, last from 10', 42, GREEN, t, 6.4)
    caption(d, 'Show a grown-up how', SUN)


# ---------- times 11 ----------
def slot(d, x, y, colour, r=62):
    d.rounded_rectangle((x - r, y - r, x + r, y + r), 24, outline=colour, width=6)


def t0(d, t):
    badge(d, 'TIMES 11 IN A FLASH', SUN)
    pop(d, W / 2, 230, '× 11', 170, SUN, t, 0.6)
    pop(d, W / 2, 430, '23 × 11', 120, CREAM, t, 4.2)
    pop(d, W / 2, 565, 'in your head!', 50, GREEN, t, 2.0)
    caption(d, 'A two-digit number times 11')


def t1(d, t):
    badge(d, 'STEP 1 · SPLIT THEM', BLUE)
    pop(d, W / 2, 170, '23 × 11', 84, CREAM, t, -1)
    born(d, glide(315, 170, t, 2.2), 370, 2, BLUE, t, 1.2, 68)
    born(d, glide(405, 550, t, 2.2), 370, 3, PINK, t, 1.8, 68)
    if t > 3.6:
        slot(d, 360, 370, SUN)
        pop(d, 360, 370, '?', 80, SUN, t, 3.8)
    pop(d, W / 2, 540, 'Leave a space', 56, SUN, t, 3.8)
    caption(d, 'Pull the two digits apart')


def t2(d, t):
    badge(d, 'STEP 2 · ADD THEM', SUN)
    born(d, 170, 370, 2, BLUE, t, -1, 68)
    born(d, 550, 370, 3, PINK, t, -1, 68)
    slot(d, 360, 370, SUN)
    pop(d, W / 2, 190, '2 + 3 = 5', 90, CREAM, t, 0.5)
    if t > 3.2:
        born(d, 360, glide(190, 370, t, 3.2), 5, SUN, t, 3.2, 56)
    pop(d, W / 2, 540, '= 253', 130, SUN, t, 4.9)
    caption(d, '23 × 11 = 253', SUN)


def t3(d, t):
    badge(d, 'BIG MIDDLE? CARRY THE 1', PINK)
    pop(d, W / 2, 155, '57 × 11', 80, CREAM, t, 1.9)
    front = 6 if t > 11.3 else 5
    born(d, 170, 350, front, GREEN if front == 6 else BLUE, t, 3.0, 68)
    born(d, 550, 350, 7, PINK, t, 3.4, 68)
    if t > 3.8:
        slot(d, 360, 350, SUN)
    pop(d, W / 2, 500, '5 + 7 = 12', 80, CREAM, t, 6.3)
    if t > 9.2:
        born(d, 360, glide(500, 350, t, 9.2), 2, SUN, t, 9.2, 54)
    if 10.3 < t <= 11.3:  # the 1 hops across to the front digit
        p = ease(t, 10.3, 1.0)
        bubble(d, 360 + (170 - 360) * p, 500 - 150 * p - 110 * 4 * p * (1 - p) / 2, 1, PINK, 36)
    pop(d, W / 2, 590, '= 627', 80, SUN, t, 12.9)
    caption(d, 'Keep the 2, send the 1 to the front', PINK)


def t4(d, t):
    badge(d, 'YOUR TURN', SUN)
    pop(d, W / 2, 175, 'Be the teacher!', 70, CREAM, t, 0.9)
    pop(d, W / 2, 310, '35 × 11', 120, SUN, t, 3.4)
    for i, x in enumerate(COLS):
        born(d, x, 470, '?', SUN if i == 1 else BLUE, t, 4.4 + i * 0.3, 62)
    pop(d, W / 2, 580, 'Split, add, pop it in', 44, GREEN, t, 5.2)
    caption(d, 'Show a grown-up how', SUN)


# ---------- squares that end in 5 ----------
def card(d, x, y, s, size, colour, t, at, w=130):
    p = ease(t, at)
    if p <= 0:
        return
    h = 80 * p
    d.rounded_rectangle((x - w * p, y - h, x + w * p, y + h), 26, fill=colour)
    text(d, x, y, s, size * p, INK)


def q0(d, t):
    badge(d, 'SQUARES THAT END IN 5', SUN)
    pop(d, W / 2, 260, '35 × 35', 130, CREAM, t, 1.3)
    pop(d, W / 2, 400, 'in your head?', 60, BLUE, t, 3.3)
    pop(d, W / 2, 530, 'You can!', 90, SUN, t, 5.5)
    caption(d, 'A number times itself')


def q1(d, t):
    badge(d, 'STEP 1 · FIRST NUMBER', BLUE)
    pop(d, W / 2, 160, '35 × 35', 84, CREAM, t, -1)
    born(d, 190, 310, 3, BLUE, t, 1.2, 72)
    pop(d, 360, 310, '×', 72, CREAM, t, 3.6)
    born(d, 530, 310, 4, PINK, t, 6.3, 72)
    pop(d, 530, 410, 'next one up', 34, PINK, t, 4.6)
    pop(d, W / 2, 530, '= 12', 130, SUN, t, 7.4)
    caption(d, 'Times it by the next number up')


def q2(d, t):
    badge(d, 'STEP 2 · ADD 25 ON THE END', PINK)
    pop(d, W / 2, 170, '35 × 35', 84, CREAM, t, -1)
    join = ease(t, 3.2, 0.6)
    card(d, 190 + 40 * join, 340, '12', 100, SUN, t, -1)
    card(d, 530 - 40 * join, 340, '25', 100, GREEN, t, 0.9)
    pop(d, W / 2, 520, '= 1225', 130, SUN, t, 3.7)
    caption(d, '35 × 35 = 1225', SUN)


def q3(d, t):
    badge(d, 'IT WORKS EVERY TIME', GREEN)
    for i, (s, a) in enumerate((('15 × 15 = ', '2'), ('25 × 25 = ', '6'), ('35 × 35 = ', '12'))):
        at, y = 0.4 + i * 1.2, 190 + i * 130
        pop(d, 300, y, s + a, 70, CREAM, t, at)
        if t > at + 0.4:
            f = 70
            x = 300 + d.textlength(s + a, font=font(f)) / 2 + 48
            d.rounded_rectangle((x - 50, y - 46, x + 50, y + 46), 20, fill=GREEN)
            text(d, x, y, '25', 62, INK)
    pop(d, W / 2, 580, 'Always ends in 25', 50, SUN, t, 4.4)
    caption(d, 'Numbers that end in 5')


def q4(d, t):
    badge(d, 'YOUR TURN', SUN)
    pop(d, W / 2, 180, 'Be the teacher!', 70, CREAM, t, 0.3)
    pop(d, W / 2, 320, '25 × 25', 130, SUN, t, 2.5)
    card(d, 205, 470, '?', 90, BLUE, t, 3.4)
    card(d, 515, 470, '25', 90, GREEN, t, 3.8)
    pop(d, W / 2, 590, 'First digit × next number up', 40, CREAM, t, 4.4)
    caption(d, 'Show a grown-up how', SUN)


# ---------- big times tables near 10 ----------
def ten(d, y, n, colour, t, at, gap_at):
    """a strip of ten squares: n filled, the rest empty"""
    for i in range(10):
        if t < at + i * 0.05:
            continue
        x = 82 + i * 57
        box = (x, y - 25, x + 50, y + 25)
        if i < n:
            d.rounded_rectangle(box, 10, fill=colour)
        else:
            d.rounded_rectangle(box, 10, outline=SUN if t > gap_at else CREAM, width=5 if t > gap_at else 2)


def n0(d, t):
    badge(d, 'TABLES NEAR 10', SUN)
    pop(d, W / 2, 230, '8 × 7', 170, CREAM, t, 0.5)
    pop(d, W / 2, 370, 'Tricky?', 70, PINK, t, 2.3)
    ten(d, 475, 8, BLUE, t, 4.2, 5.8)
    ten(d, 555, 7, PINK, t, 4.6, 5.8)
    caption(d, 'How far is each number from 10?')


def n1(d, t):
    badge(d, 'STEP 1 · FIND THE GAPS', BLUE)
    pop(d, 160, 160, '8', 90, BLUE, t, 0.2)
    ten(d, 240, 8, BLUE, t, -1, 1.3)
    pop(d, 480, 160, 'needs 2', 56, SUN, t, 1.3)
    pop(d, 160, 390, '7', 90, PINK, t, 2.5)
    ten(d, 470, 7, PINK, t, -1, 3.5)
    pop(d, 480, 390, 'needs 3', 56, SUN, t, 3.5)
    caption(d, 'The empty squares are the gaps')


def gaps(d, t, cross_at):
    born(d, 190, 180, 8, BLUE, t, -1, 62)
    born(d, 190, 340, 7, PINK, t, -1, 62)
    born(d, 530, 180, 2, SUN, t, -1, 52)
    born(d, 530, 340, 3, SUN, t, -1, 52)
    if t > cross_at:
        line(d, (258, 195), (472, 326), t, cross_at, GREEN, head=False)


def n2(d, t):
    badge(d, 'STEP 2 · THE TENS', GREEN)
    gaps(d, t, 1.6)
    pop(d, W / 2, 480, '8 − 3 = 5', 90, GREEN, t, 3.9)
    pop(d, W / 2, 585, 'that is 5 tens', 56, SUN, t, 6.6)
    caption(d, 'Take one gap from the other number')


def n3(d, t):
    badge(d, 'STEP 3 · THE ONES', PINK)
    gaps(d, t, 99)
    if t > 1.0:
        frame_box(d, (466, 118, 594, 404), SUN)
    pop(d, W / 2, 470, '2 × 3 = 6', 84, SUN, t, 3.0)
    pop(d, W / 2, 580, '8 × 7 = 56', 96, CREAM, t, 7.8)
    caption(d, '5 tens and 6 ones make 56', SUN)


def n4(d, t):
    badge(d, 'YOUR TURN', SUN)
    pop(d, W / 2, 175, 'Be the teacher!', 70, CREAM, t, 0.4)
    pop(d, W / 2, 310, '9 × 6', 130, SUN, t, 3.0)
    ten(d, 450, 9, BLUE, t, 3.8, 4.8)
    ten(d, 525, 6, PINK, t, 4.1, 4.8)
    pop(d, W / 2, 595, 'Count the gaps first', 42, GREEN, t, 5.0)
    caption(d, 'Show a grown-up how', SUN)


VIDEOS = {'friends-of-10': ([f0, f1, f2, f3, f4], (2, 9)), 'take-from-1000': ([k0, k1, k2, k3, k4], (1, 10)),
          'times-11': ([t0, t1, t2, t3, t4], (2, 9)), 'squares-of-5': ([q0, q1, q2, q3, q4], (2, 9)),
          'near-10': ([n0, n1, n2, n3, n4], (3, 10))}


def background(vid):
    art = Image.open(os.path.join(ROOT, 'tools', 'hands', f'bg-{vid}.jpg')).convert('RGBA').resize((W, W), Image.LANCZOS)
    shade = Image.new('RGBA', (W, W), PANEL + (30,))
    ImageDraw.Draw(shade).rounded_rectangle((34, 90, W - 34, 632), 44, fill=(6, 18, 44, 172))
    return Image.alpha_composite(art, shade).convert('RGB')


def render(bg, scene, t):
    im = bg.copy()
    scene(ImageDraw.Draw(im), t)
    return im


def make(vid):
    scenes, (ps, pt) = VIDEOS[vid]
    bg = background(vid)
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, scene in enumerate(scenes):
            wav, mp4 = os.path.join(tmp, f'{i}.wav'), os.path.join(tmp, f'{i}.mp4')
            ff('-i', os.path.join(ROOT, 'tools', 'narration', vid, f'{i}.mp3'), wav)
            info = sf.info(wav)
            secs = info.frames / info.samplerate + 0.5
            p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{W}', '-r', str(FPS), '-i', '-',
                                  '-i', wav, '-af', 'apad', '-t', f'{secs:.2f}', '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p',
                                  '-c:a', 'aac', '-b:a', '96k', '-ar', '24000', mp4], stdin=subprocess.PIPE)
            for n in range(int(secs * FPS) + 1):
                try:
                    p.stdin.write(render(bg, scene, n / FPS).tobytes())
                except (BrokenPipeError, OSError):
                    break  # ffmpeg has all it needs for this length
            try:
                p.stdin.close()
            except OSError:
                pass
            if p.wait():
                raise SystemExit(f'{vid} scene {i} failed')
            parts.append(mp4)
        lst = os.path.join(tmp, 'list.txt')
        open(lst, 'w').write(''.join(f"file '{x.replace(os.sep, '/')}'\n" for x in parts))
        ff('-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', os.path.join(ROOT, 'videos', vid + '.mp4'))
    render(bg, scenes[ps], pt).save(os.path.join(ROOT, 'videos', vid + '.jpg'), quality=85)
    print('made', vid)


if __name__ == '__main__':
    for v in sys.argv[1:] or VIDEOS:
        make(v)
