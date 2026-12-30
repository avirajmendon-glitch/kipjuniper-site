"""Animated ticket-trick video (teen times tables) over the Flow carnival picture, timed to the narration
in tools/narration/ticket-trick/. Writes videos/ticket-trick.mp4 and .jpg. Needs Pillow, soundfile, ffmpeg."""
import os, subprocess, tempfile
import soundfile as sf
from PIL import Image, ImageDraw
from videos import font, ROOT

W, FPS = 720, 20
SUN, CREAM, INK, BLUE, PINK, GREEN, NAVY = '#FFC53D', '#FBF6EA', '#16262B', '#4FD3FF', '#FF5D8F', '#66D19E', (6, 18, 44)
NAR = os.path.join(ROOT, 'tools', 'narration', 'ticket-trick')

bg = Image.open(os.path.join(ROOT, 'tools', 'hands', 'tickets.jpg')).convert('RGBA').resize((W, W), Image.LANCZOS)
BG = Image.alpha_composite(bg, Image.new('RGBA', (W, W), NAVY + (222,))).convert('RGB')


def ease(t, start, dur=0.45):
    p = min(max((t - start) / dur, 0), 1)
    return 1 - (1 - p) ** 3


def text(d, x, y, s, size, fill):
    d.text((x, y), s, font=font(max(int(size), 1)), fill=fill, anchor='mm')


def pop(d, x, y, s, size, fill, t, at):
    """text that bounces in at time `at`"""
    p = ease(t, at)
    if p > 0:
        text(d, x, y, s, size * (0.6 + 0.4 * p + 0.25 * p * (1 - p)), fill)


def badge(d, label, colour):
    f = font(30)
    w = d.textlength(label, font=f) + 56
    d.rounded_rectangle((W / 2 - w / 2, 22, W / 2 + w / 2, 74), 26, outline=colour, width=3, fill=(16, 34, 70))
    text(d, W / 2, 48, label, 30, colour)


def sum_row(d, a, b, t, at=0, glow=None):
    pop(d, 190, 150, str(a), 110, SUN if glow == 'a' else CREAM, t, at)
    pop(d, 360, 152, '×', 80, '#A9B9E8', t, at + 0.15)
    pop(d, 530, 150, str(b), 110, CREAM, t, at + 0.3)


def tag(d, x, value, t, at, colour):
    p = ease(t, at)
    if p <= 0:
        return
    y = 205 + 30 * p
    d.rounded_rectangle((x - 46, y - 26, x + 46, y + 26), 26, fill=colour)
    text(d, x, y, value, 36, INK)


def line(d, a, b, t, at, colour, dur=0.6, head=True):
    p = ease(t, at, dur)
    if p <= 0:
        return
    end = (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)
    d.line((a, end), fill=colour, width=7)
    if head and p > 0.9:
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / n, dy / n
        d.polygon([b, (b[0] - 22 * ux - 12 * uy, b[1] - 22 * uy + 12 * ux), (b[0] - 22 * ux + 12 * uy, b[1] - 22 * uy - 12 * ux)], fill=colour)


def boxes(d, left, right, red=False):
    text(d, 200, 318, 'LEFT BOX', 24, SUN)
    text(d, 520, 318, 'RIGHT BOX · 1 digit', 24, PINK if red else BLUE)
    d.rounded_rectangle((70, 340, 330, 500), 24, fill=(20, 40, 82), outline=SUN, width=5)
    d.rounded_rectangle((390, 340, 650, 500), 24, fill=(70, 16, 40) if red else (14, 52, 82), outline=PINK if red else BLUE, width=5)
    # the right box is a ticket: two notches and a dashed tear line
    for x in (390, 650):
        d.ellipse((x - 16, 404, x + 16, 436), fill=(8, 20, 46), outline=PINK if red else BLUE, width=4)
    for y in range(352, 490, 20):
        d.line((600, y, 600, y + 10), fill=PINK if red else BLUE, width=3)
    if left is not None:
        text(d, 200, 420, left[0], left[1], SUN)
    if right is not None:
        text(d, 505, 420, right[0], right[1], BLUE)


def caption(d, s, colour=CREAM):
    d.rounded_rectangle((30, 650, W - 30, 706), 28, fill=(3, 10, 28))
    text(d, W / 2, 678, s, 30, colour)


def grow(t, at, size=92):
    p = ease(t, at)
    return int(size * (0.5 + 0.5 * p)) if p > 0 else 0


def s0(d, t):
    badge(d, 'THE TICKET TRICK', SUN)
    sum_row(d, 12, 13, t, 3.3)
    tag(d, 190, '+2', t, 10.8, BLUE)
    tag(d, 530, '+3', t, 12.7, BLUE)
    if t >= 5.6:
        boxes(d, ('?', 80), ('?', 80))
    if t < 3.3:
        pop(d, W / 2, 200, 'Times tables', 70, CREAM, t, 0.1)
        pop(d, W / 2, 290, '11 to 19', 96, SUN, t, 0.8)
    pop(d, W / 2, 575, '12 is 2 past 10', 40, BLUE, t, 10.8)
    pop(d, W / 2, 620, '13 is 3 past 10', 40, BLUE, t, 12.7)
    caption(d, 'Give each number a ticket', SUN)


def s1(d, t):
    badge(d, 'STEP 1 · LEFT BOX: ADD', SUN)
    sum_row(d, 12, 13, t, -1, 'a' if t > 2.0 else None)
    tag(d, 190, '+2', t, -1, BLUE)
    tag(d, 530, '+3', t, -1, SUN if t > 2.6 else BLUE)
    boxes(d, ('15', grow(t, 6.2)) if t > 6.2 else ('?', 80), ('?', 80))
    line(d, (245, 185), (478, 232), t, 2.6, SUN)
    pop(d, W / 2, 580, '12 + 3 = 15', 62, SUN, t, 5.4)
    caption(d, 'Add across: number + the OTHER ticket')


def s2(d, t):
    badge(d, 'STEP 2 · RIGHT BOX: MULTIPLY', BLUE)
    sum_row(d, 12, 13, t, -1)
    tag(d, 190, '+2', t, -1, SUN)
    tag(d, 530, '+3', t, -1, SUN)
    boxes(d, ('15', 92), ('6', grow(t, 4.8)) if t > 4.8 else ('?', 80))
    line(d, (240, 235), (480, 235), t, 1.9, BLUE, head=False)
    if t > 2.2:
        d.rounded_rectangle((334, 214, 386, 256), 20, fill=(16, 34, 70), outline=BLUE, width=3)
        text(d, 360, 235, '×', 34, BLUE)
    if t < 6.6:
        pop(d, W / 2, 580, '2 × 3 = 6', 62, BLUE, t, 3.8)
    else:
        pop(d, 328, 575, '15', 100, SUN, t, 6.6)
        pop(d, 420, 575, '6', 100, BLUE, t, 6.9)
        if t > 7.6:
            d.rounded_rectangle((230, 622, 490, 646), 12, fill=GREEN)
            text(d, 360, 634, '12 × 13 = 156', 22, INK)
    caption(d, 'Multiply the two tickets')


def s3(d, t):
    badge(d, 'THE TWIST: TOO MANY DIGITS', PINK)
    sum_row(d, 16, 14, t, 3.7)
    tag(d, 190, '+6', t, 4.6, BLUE)
    tag(d, 530, '+4', t, 5.0, BLUE)
    red = 7.6 < t < 10.4 or 2.4 < t < 3.7
    left = ('20', grow(t, 5.6)) if t > 5.6 else ('?', 80)
    right = ('24', grow(t, 7.0)) if t > 7.0 else ('?', 80)
    if t > 10.0:
        left, right = ('22', grow(t, 10.0)), ('4', 92)
    elif t > 8.9:
        right = ('4', 92)
    boxes(d, left, right, red)
    if 7.6 < t <= 8.9:  # circle the digit that does not fit
        d.ellipse((436, 374, 498, 468), outline=PINK, width=7)
    if 8.9 < t <= 10.0:  # the spare 2 jumps across to the left box
        p = ease(t, 8.9, 1.0)
        x, y = 468 + (260 - 468) * p, 420 - 150 * 4 * p * (1 - p) * 0.6
        d.ellipse((x - 36, y - 46, x + 36, y + 46), fill=PINK)
        text(d, x, y, '2', 72, CREAM)
    if 5.6 < t < 7.0:
        pop(d, W / 2, 580, '16 + 4 = 20', 56, SUN, t, 5.6)
    elif 7.0 <= t < 8.9:
        pop(d, W / 2, 580, '6 × 4 = 24', 56, BLUE, t, 7.0)
    elif 8.9 <= t < 10.5:
        pop(d, W / 2, 580, '20 + 2 = 22', 56, SUN, t, 8.9)
    elif t >= 10.5:
        pop(d, 318, 575, '22', 100, SUN, t, 10.5)
        pop(d, 405, 575, '4', 100, BLUE, t, 10.7)
    elif t < 3.7:
        pop(d, W / 2, 580, 'Only 1 digit fits on the right!', 40, PINK, t, 2.4)
    caption(d, 'One ticket holds one digit' if t < 8.9 else 'Send the extra digit across', PINK if t < 8.9 else SUN)


def s4(d, t):
    badge(d, 'DID YOU KNOW?', GREEN)
    pop(d, W / 2, 230, '12 × 12', 120, CREAM, t, 0.8)
    pop(d, W / 2, 370, '= 144', 120, SUN, t, 3.0)
    pop(d, W / 2, 500, 'People call that a "gross"', 44, BLUE, t, 5.5)


def s5(d, t):
    badge(d, 'YOUR TURN', SUN)
    if t < 2.6:
        pop(d, W / 2, 330, 'Be the teacher!', 72, CREAM, t, 0.1)
    else:  # the numbers take the top, so the words move below the boxes
        sum_row(d, 11, 14, t, 2.6)
        tag(d, 190, '+?', t, 3.2, BLUE)
        tag(d, 530, '+?', t, 3.2, BLUE)
        if t > 3.2:
            boxes(d, ('?', 90), ('?', 90))
        pop(d, W / 2, 575, 'Be the teacher!', 62, CREAM, t, 2.8)
    caption(d, 'Show a grown-up how', SUN)


SCENES = [s0, s1, s2, s3, s4, s5]


def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


def render(scene, t):
    im = BG.copy()
    scene(ImageDraw.Draw(im), t)
    return im


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, scene in enumerate(SCENES):
            wav, mp4 = os.path.join(tmp, f'{i}.wav'), os.path.join(tmp, f'{i}.mp4')
            ff('-i', os.path.join(NAR, f'{i}.mp3'), wav)
            info = sf.info(wav)
            secs = info.frames / info.samplerate + 0.7
            p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{W}', '-r', str(FPS), '-i', '-',
                                  '-i', wav, '-af', 'apad', '-t', f'{secs:.2f}', '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p',
                                  '-c:a', 'aac', '-b:a', '96k', '-ar', '24000', mp4], stdin=subprocess.PIPE)
            for n in range(int(secs * FPS) + 1):
                try:
                    p.stdin.write(render(scene, n / FPS).tobytes())
                except (BrokenPipeError, OSError):
                    break  # ffmpeg has all it needs for this length
            try:
                p.stdin.close()
            except OSError:
                pass
            if p.wait():
                raise SystemExit(f'scene {i} failed')
            parts.append(mp4)
        lst = os.path.join(tmp, 'list.txt')
        open(lst, 'w').write(''.join(f"file '{x.replace(os.sep, '/')}'\n" for x in parts))
        ff('-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', os.path.join(ROOT, 'videos', 'ticket-trick.mp4'))
    render(s2, 9).save(os.path.join(ROOT, 'videos', 'ticket-trick.jpg'), quality=85)
    print('made videos/ticket-trick.mp4')
