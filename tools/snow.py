"""Animates a still picture into a looping 7s background video with gentle falling snow (v/iceage.mp4 + .jpg).
Usage: snow.py <picture>"""
import math, os, random, subprocess, sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, N = 1280, 720, 24, 24 * 7
src = Image.open(sys.argv[1]).convert('RGB')
s = max(W / src.width, H / src.height) * 1.08
big = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
random.seed(4)
flakes = [(random.random() * W, random.random() * H, random.uniform(1.5, 4.5), random.randint(1, 2), random.random() * 6.3) for _ in range(150)]
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-crf', '27', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart',
                       os.path.join(ROOT, 'v', 'iceage.mp4')], stdin=subprocess.PIPE)
for n in range(N):
    t = n / N
    zoom = 1 + 0.04 * (1 - math.cos(2 * math.pi * t)) / 2  # in and out again, so the loop has no jump
    cw, ch = W * 1.04 / zoom, H * 1.04 / zoom
    x, y = (big.width - cw) / 2, (big.height - ch) / 2
    frame = big.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch))
    layer = Image.new('RGBA', (W, H))
    d = ImageDraw.Draw(layer)
    for fx, fy, r, falls, phase in flakes:  # each flake falls a whole number of screens per loop
        py = (fy + t * falls * H) % H
        px = fx + 14 * math.sin(2 * math.pi * t + phase)
        d.ellipse((px - r, py - r, px + r, py + r), fill=(255, 255, 255, 210))
    frame.paste(layer, (0, 0), layer)
    if n == 0:
        frame.save(os.path.join(ROOT, 'v', 'iceage.jpg'), quality=80)
    ff.stdin.write(frame.tobytes())
ff.stdin.close()
ff.wait()
print('made v/iceage.mp4')
