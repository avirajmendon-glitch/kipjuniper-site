"""Makes one short explainer video per maths trick into videos/. Run by hand, not by build.py.
Narration is read from tools/narration/<video>/<scene>.mp3. Needs Pillow, soundfile and ffmpeg."""
import os, subprocess, tempfile, textwrap
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = 720
NIGHT, SUN, CREAM, LEAF, INK, SKIN, GREY = '#073038', '#FFC53D', '#FBF6EA', '#66D19E', '#16262B', '#F2B98F', '#7C9196'


def font(size):
    for f in ('comicbd.ttf', 'arialbd.ttf', 'DejaVuSans-Bold.ttf'):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def centred(d, y, text, size, fill, width=26):
    f = font(size)
    for line in textwrap.wrap(text, width):
        d.text((W / 2, y), line, font=f, fill=fill, anchor='ma')
        y += size * 1.3
    return y


TIPS = [(100, 444), (144, 388), (200, 368), (266, 388), (332, 504), (396, 504), (454, 388), (518, 368), (574, 388), (620, 440)]


def hand_frame(title, scene):
    """Flow-painted hands (tools/hands/h<bent finger>.jpg) with exact numbers drawn on top."""
    head, lines, fold = scene[1], scene[2], scene[3]
    im = Image.open(os.path.join(ROOT, 'tools', 'hands', f'h{fold}.jpg')).convert('RGB').resize((W, W), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, W - 20, 100), 28, fill=SUN)
    d.text((W / 2, 60), title, font=font(34), fill=INK, anchor='mm')
    y = centred(d, 124, head, 56, CREAM)
    for t in lines:
        y = centred(d, y + 4, t, 38, SUN, 32)
    for n, (x, tip) in enumerate(TIPS, 1):
        bent = n == fold
        tip += 66 if bent else 0
        fill = SUN if fold == 0 or bent else (LEAF if n < fold else '#8FD0FF')
        cy = tip - 30
        d.ellipse((x - 22, cy - 22, x + 22, cy + 22), fill=fill)
        d.text((x, cy), 'X' if bent else str(n), font=font(26), fill=INK, anchor='mm')
    return im


def ticket_frame(title, scene):
    """Flow-painted tickets (tools/hands/tickets.jpg) with exact numbers drawn on top."""
    head, lines, t = scene[1], scene[2], scene[3]
    im = Image.open(os.path.join(ROOT, 'tools', 'hands', 'tickets.jpg')).convert('RGBA').resize((W, W), Image.LANCZOS)
    shade = Image.new('RGBA', (W, W))
    ImageDraw.Draw(shade).rounded_rectangle((30, 116, W - 30, 362), 30, fill=(8, 24, 52, 215))
    im = Image.alpha_composite(im, shade).convert('RGB')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, W - 20, 100), 28, fill=SUN)
    d.text((W / 2, 60), title, font=font(34), fill=INK, anchor='mm')
    y = centred(d, 128, head, 74, CREAM, 18) + 10
    for n, line in enumerate(lines):
        y = centred(d, y + 6, line, 36, CREAM if n == 0 else SUN, 32)
    for x, label, key in ((212, 'LEFT BOX', 'left'), (526, 'RIGHT BOX', 'right')):
        if t[key]:
            d.text((x, 486), label, font=font(22), fill='#7A5418', anchor='mm')
            d.text((x, 548), t[key], font=font(78), fill=INK, anchor='mm')
    return im


def frame(title, scene, path):
    if len(scene) > 3 and isinstance(scene[3], dict):
        ticket_frame(title, scene).save(path)
        return
    if len(scene) > 3:
        hand_frame(title, scene).save(path)
        return
    im = Image.new('RGB', (W, W), NIGHT)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, W - 20, 100), 28, fill=SUN)
    d.text((W / 2, 60), title, font=font(34), fill=INK, anchor='mm')
    head, lines = scene[1], scene[2]
    y = centred(d, 130, head, 44, CREAM) + 16
    for t in lines:
        f = font(56 if len(t) < 16 else 40)
        wrapped = textwrap.wrap(t, 16 if len(t) < 16 else 28)
        box = len(wrapped) * f.size * 1.3 + 36
        d.rounded_rectangle((60, y, W - 60, y + box), 26, fill=CREAM)
        yy = y + 18
        for w in wrapped:
            d.text((W / 2, yy), w, font=f, fill=INK, anchor='ma')
            yy += f.size * 1.3
        y += box + 18
    im.save(path)


def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


def make(k, vid, title, scenes):
    out = os.path.join(ROOT, 'videos')
    os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        parts = []
        for i, scene in enumerate(scenes):
            if not os.path.exists(os.path.join(ROOT, 'tools', 'narration', vid, f'{i}.mp3')):
                continue  # no recording yet for this scene
            png, wav, mp4 = (os.path.join(t, f'{i}.{x}') for x in ('png', 'wav', 'mp4'))
            frame(title, scene, png)
            ff('-i', os.path.join(ROOT, 'tools', 'narration', vid, f'{i}.mp3'), wav)
            info = sf.info(wav)
            secs = info.frames / info.samplerate + 0.6
            ff('-loop', '1', '-framerate', '12', '-i', png, '-i', wav, '-af', 'apad', '-t', f'{secs:.2f}',
               '-c:v', 'libx264', '-tune', 'stillimage', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '80k', '-ar', '24000', mp4)
            parts.append(mp4)
        frame(title, scenes[0], os.path.join(out, vid + '.png'))
        ff('-i', os.path.join(out, vid + '.png'), '-q:v', '4', os.path.join(out, vid + '.jpg'))
        os.remove(os.path.join(out, vid + '.png'))
        lst = os.path.join(t, 'list.txt')
        open(lst, 'w').write(''.join(f"file '{p.replace(os.sep, '/')}'\n" for p in parts))
        ff('-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', os.path.join(out, vid + '.mp4'))
    print('made', vid)


def ending(teach):
    return [("Wasn't that fun? Now you are the teacher! " + teach, "You're the teacher now!", [teach])]


def did(fact_say, fact_show):
    return ('Did you know? ' + fact_say, 'Did you know?', [fact_show])


VIDEOS = [
    ('nines', 'The 9 times finger trick', [
        ("Ooh, let's learn a cool trick! Your hands can do the nine times table. Hold up all ten fingers... ready? Count them from the left!", 'Hold up 10 fingers', ['Count from the left'], 0),
        ("Let's try three times nine. Bend down finger number three.", '3 × 9', ['Bend finger 3'], 3),
        ("Count the fingers before the bent one. Two! Those are the tens. Count the fingers after it. Seven! Those are the ones. Twenty seven!", '3 × 9 = 27', ['2 tens and 7 ones'], 3),
        ("Your turn to shout it out. Seven times nine. Bend finger seven. How many before it? How many after it?", '7 × 9 = ?', ['Bend finger 7'], 7),
        ("Six before, and three after. Sixty three! You did it!", '7 × 9 = 63', ['6 tens and 3 ones'], 7),
        did('Add the two digits of any answer up to ten nines, and you always get nine. Six and three make nine!', '6 + 3 = 9'),
    ] + ending('Show a grown-up 4 × 9 with your fingers.')),
    ('friends-of-10', 'Friends of 10', [
        ("Every number from one to nine has a best friend. Together they make ten!", 'Number best friends', ['Together they make 10']),
        ("Seven's friend is three. Six's friend is four. Five is friends with another five.", 'Meet the friends', ['7 + 3', '6 + 4', '5 + 5']),
        ("So when you see eight plus seven plus two, hug the friends first. Eight and two make ten. Then add seven. Seventeen!", '8 + 7 + 2', ['8 + 2 = 10', '10 + 7 = 17']),
        did('We count in tens, and you have ten fingers to help you!', '10 fingers, 10 friends'),
    ] + ending("Tell a grown-up who is 9's best friend.")),
    ('take-from-1000', 'Take away from 1000', [
        ("Here is a magic rule with no borrowing. All from nine, and the last from ten.", 'The magic rule', ['All from 9', 'Last from 10']),
        ("Let's do one thousand take away four hundred and fifty seven. Nine take four is five. Nine take five is four.", '1000 − 457', ['9 − 4 = 5', '9 − 5 = 4']),
        ("The last one is from ten. Ten take seven is three. Five, four, three. Five hundred and forty three!", '1000 − 457 = 543', ['10 − 7 = 3']),
        did('This works because one thousand is nine hundred and ninety nine, plus one.', '1000 = 999 + 1'),
    ] + ending('Teach a grown-up 1000 − 284.')),
    ('times-11', 'Times 11', [
        ("Want to multiply by eleven in a flash? Split the two numbers apart.", '23 × 11', ['2  _  3']),
        ("Add them, two plus three is five, and pop it in the middle. Two hundred and fifty three!", '23 × 11 = 253', ['2 + 3 = 5', '2  5  3']),
        ("If the middle makes ten or more, carry the one to the front. Fifty seven times eleven is six hundred and twenty seven.", '57 × 11 = 627', ['5 + 7 = 12', 'carry the 1']),
        did('One hundred and eleven times one hundred and eleven makes one, two, three, two, one!', '111 × 111 = 12321'),
    ] + ending('Show a grown-up 35 × 11.')),
    ('squares-of-5', 'Squares that end in 5', [
        ("Can you work out thirty five times thirty five in your head? You can!", '35 × 35', ['= ?']),
        ("Take the first number, three. Multiply it by the next number, four. That is twelve.", 'Step 1', ['3 × 4 = 12']),
        ("Now write twenty five after it. One thousand, two hundred and twenty five!", 'Step 2', ['12 and 25', '35 × 35 = 1225']),
        did('When a number ending in five is multiplied by itself, the answer always ends in twenty five.', 'It always ends in 25'),
    ] + ending('Teach a grown-up 25 × 25.')),
    ('near-10', 'Big times tables near 10', [
        ("Eight times seven can feel tricky. Let's ask how far each number is from ten.", '8 × 7', ['8 needs 2', '7 needs 3']),
        ("Take one gap from the other number. Eight take three is five. That is five tens.", 'The tens', ['8 − 3 = 5']),
        ("Now multiply the gaps. Two times three is six. Put them together. Fifty six!", '8 × 7 = 56', ['2 × 3 = 6']),
        did('You can swap the numbers around. Seven times eight is fifty six too!', '7 × 8 = 8 × 7'),
    ] + ending('Show a grown-up 9 × 6.')),
    ('ticket-trick', 'The ticket trick', [
        ('', '12 × 13', ['How far past 10?', '12 gets +2     13 gets +3'], {'left': '+2', 'right': '+3'}),
        ('', '12 × 13', ['Left box: add', '12 + 3 = 15'], {'left': '15', 'right': '?'}),
        ('', '12 × 13 = 156', ['Right box: multiply', '2 × 3 = 6'], {'left': '15', 'right': '6'}),
        ('', '16 × 14 = 224', ['Only one digit on the right!', '20 and 24: send the 2 across'], {'left': '22', 'right': '4'}),
        ('', 'Did you know?', ['12 × 12 = 144', 'People call that a gross'], {'left': '', 'right': ''}),
        ('', 'Your turn!', ['Be the teacher:', 'show a grown-up 11 × 14'], {'left': '?', 'right': '?'}),
    ]),
]

if __name__ == '__main__':
    import sys
    voice = None
    for v in VIDEOS:
        if len(sys.argv) == 1 or v[0] in sys.argv[1:]:
            make(voice, *v)
