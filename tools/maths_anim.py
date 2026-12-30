"""Animated maths-trick videos over Flow pictures (tools/hands/bg-<video>.jpg), timed to the narration in
tools/narration/<video>/. Writes videos/<video>.mp4 and .jpg. Needs Pillow, soundfile, ffmpeg.
Run:  python tools/maths_anim.py [video ...]"""
import os, subprocess, sys, tempfile
import soundfile as sf
from PIL import Image, ImageDraw
from videos import ROOT
from ticket_anim import W, FPS, SUN, CREAM, INK, BLUE, PINK, GREEN, ease, text, pop, badge, caption, ff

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


VIDEOS = {'friends-of-10': ([f0, f1, f2, f3, f4], (2, 9)), 'take-from-1000': ([k0, k1, k2, k3, k4], (1, 10))}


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
