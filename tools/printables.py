#!/usr/bin/env python3
"""Makes the free printables (PDF, US letter) into /free/."""
import math, random, os, re
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from shapely.geometry import Polygon
from shapely.ops import unary_union

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'free')
FONTS = '/home/claude/ka'
pdfmetrics.registerFont(TTFont('Head', f'{FONTS}/fraunces-latin-800-normal.ttf'))
pdfmetrics.registerFont(TTFont('Body', f'{FONTS}/atkinson-hyperlegible-latin-700-normal.ttf'))
W, H = letter
INK = (0.11, 0.17, 0.31)
random.seed(7)

def header(c, title, sub, age):
    c.setFillColorRGB(*INK)
    c.setFont('Head', 28); c.drawCentredString(W/2, H-62, title)
    c.setFont('Body', 13); c.drawCentredString(W/2, H-84, sub)
    c.setFont('Body', 10); c.setFillColorRGB(0.35, 0.4, 0.5)
    c.drawCentredString(W/2, 28, f'{age}  ·  Free from kipjuniper.com  ·  Hazel & Jasper Books')
    c.setFillColorRGB(*INK)

# ---- the friendly dino from the website (SVG coords 520x420, y down) ----
def parse(d):
    toks = re.findall(r'[MLQTZ]|-?\d+\.?\d*', d); pts = []; i = 0; cur = (0, 0); lastc = None; cmd = None
    def num():
        nonlocal i; v = float(toks[i]); i += 1; return v
    while i < len(toks):
        if toks[i] in 'MLQTZ': cmd = toks[i]; i += 1
        if cmd == 'Z': continue
        if cmd in 'ML': cur = (num(), num()); pts.append(cur); lastc = None
        elif cmd == 'Q':
            c1 = (num(), num()); p = (num(), num())
            for t in [k/12 for k in range(1, 13)]:
                pts.append(((1-t)**2*cur[0]+2*(1-t)*t*c1[0]+t*t*p[0], (1-t)**2*cur[1]+2*(1-t)*t*c1[1]+t*t*p[1]))
            lastc = c1; cur = p
        elif cmd == 'T':
            c1 = (2*cur[0]-lastc[0], 2*cur[1]-lastc[1]) if lastc else cur; p = (num(), num())
            for t in [k/12 for k in range(1, 13)]:
                pts.append(((1-t)**2*cur[0]+2*(1-t)*t*c1[0]+t*t*p[0], (1-t)**2*cur[1]+2*(1-t)*t*c1[1]+t*t*p[1]))
            lastc = c1; cur = p
    return pts

def ell(cx, cy, rx, ry, n=48):
    return [(cx+rx*math.cos(2*math.pi*k/n), cy+ry*math.sin(2*math.pi*k/n)) for k in range(n)]

R = [  # id, points, colour number
 ('ground', parse('M-10 362 Q120 330 260 352 T530 344 L530 430 L-10 430Z'), 1),
 ('sun', ell(448, 78, 40, 40), 2),
 ('tail', parse('M168 262 Q96 282 34 222 Q30 214 40 216 Q100 246 176 226Z'), 4),
 ('p1', parse('M158 212 L182 150 Q186 144 190 150 L216 196Z'), 3),
 ('p2', parse('M204 186 L238 120 Q242 114 246 120 L274 180Z'), 3),
 ('p3', parse('M262 180 L292 132 Q296 126 300 132 L318 194Z'), 3),
 ('leg1', parse('M176 296 L176 352 Q176 364 190 364 L214 364 Q226 364 226 352 L226 312Z'), 4),
 ('leg2', parse('M282 304 L282 352 Q282 364 296 364 L320 364 Q332 364 332 352 L332 298Z'), 4),
 ('body', ell(250, 252, 112, 80), 4),
 ('belly', ell(258, 284, 66, 34), 2),
 ('head', ell(372, 192, 62, 50), 4),
 ('egg', parse('M86 300 Q116 300 118 346 Q118 372 86 372 Q54 372 54 346 Q56 300 86 300Z'), 5),
]

def to_pdf(pts, x0, y0, s):
    return [(x0 + x*s, y0 - y*s) for x, y in pts]

def poly(c, pts, fill=None, lw=4):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.setLineWidth(lw); c.setLineJoin(1); c.setStrokeColorRGB(*INK)
    if fill: c.setFillColorRGB(*fill); c.drawPath(p, stroke=1, fill=1)
    else: c.drawPath(p, stroke=1, fill=0)

def eye(c, x0, y0, s):
    c.setFillColorRGB(*INK); c.circle(x0+392*s, y0-180*s, 10*s, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1); c.circle(x0+395*s, y0-176*s, 3.5*s, stroke=0, fill=1)
    c.setStrokeColorRGB(*INK); c.setLineWidth(4)
    p = c.beginPath(); pts = to_pdf(parse('M384 214 Q404 230 424 210'), x0, y0, s); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.drawPath(p, stroke=1, fill=0)

# ---- 1. colour by number (4-6) ----
def colour_by_number():
    c = canvas.Canvas(f'{OUT}/dino-colour-by-number.pdf', pagesize=letter)
    header(c, 'Colour by Number', 'Find each number and colour it in with the matching colour.', 'Ages 4 to 6')
    s = 1.0; x0 = (W - 520*s)/2; y0 = H - 130
    clip = Polygon([(0, 0), (520, 0), (520, 400), (0, 400)])
    for _, pts, n in R:
        poly_s = Polygon(pts).intersection(clip)
        pp = list(poly_s.exterior.coords) if poly_s.geom_type == 'Polygon' else pts
        poly(c, to_pdf(pp, x0, y0, s))
    eye(c, x0, y0, s)
    c.setFillColorRGB(*INK); c.setFont('Body', 18)
    for name, pts, n in R:
        poly_s = Polygon(pts).intersection(clip)
        pt = poly_s.representative_point()
        if name == 'head': pt = type(pt)(345, 200)
        x, y = to_pdf([(pt.x, pt.y)], x0, y0, s)[0]
        c.drawCentredString(x, y-6, str(n))
    key = [(1, 'green', (0.28, 0.7, 0.42)), (2, 'yellow', (1, 0.77, 0.24)), (3, 'orange', (1, 0.54, 0.24)), (4, 'purple', (0.54, 0.36, 0.96)), (5, 'blue', (0.24, 0.61, 0.91))]
    bx = 70; by = 210
    c.setFont('Head', 16); c.drawString(bx, by+40, 'Colour key')
    for i, (n, name, col) in enumerate(key):
        x = bx + i*96 + (0 if i < 3 else 0)
        if i >= 3: x = bx + (i-3)*150; by2 = by - 40
        else: x = bx + i*150; by2 = by
        by_ = by2
        c.setFillColorRGB(*col); c.setStrokeColorRGB(*INK); c.setLineWidth(2); c.roundRect(x, by_-6, 26, 26, 6, stroke=1, fill=1)
        c.setFillColorRGB(*INK); c.setFont('Body', 14); c.drawString(x+34, by_+2, f'{n} = {name}')
    c.setFont('Body', 12)
    c.drawString(70, 110, 'Grown-up tip: say the colour names together, then ask "What colour is your')
    c.drawString(70, 94, 'favourite dinosaur?" Scientists still aren\'t sure what colour most dinosaurs were!')
    c.showPage(); c.save()

# ---- 2. dot to dot (4-6) ----
def dot_to_dot():
    c = canvas.Canvas(f'{OUT}/dino-dot-to-dot.pdf', pagesize=letter)
    header(c, 'Dino Dot-to-Dot', 'Join the dots from 1 to 40 to find a hidden dinosaur. Then colour it in!', 'Ages 4 to 6')
    shape = unary_union([Polygon(p).buffer(0) for n, p, _ in R if n not in ('ground', 'sun', 'egg', 'belly')]).simplify(2)
    ring = shape.exterior
    L = ring.length; N = 40
    start = min(range(len(ring.coords)), key=lambda i: ring.coords[i][0])  # tail tip-ish
    pts = [ring.interpolate((k/N)*L) for k in range(N)]
    s = 1.0; x0 = (W - 520*s)/2; y0 = H - 150
    c.setFont('Body', 11)
    for k, p in enumerate(pts):
        x, y = to_pdf([(p.x, p.y)], x0, y0, s)[0]
        c.setFillColorRGB(*INK); c.circle(x, y, 3.2, stroke=0, fill=1)
        c.drawString(x+5, y+4, str(k+1))
    eye(c, x0, y0, s)
    # a few easy extras to colour
    poly(c, to_pdf(R[11][1], x0, y0, s), lw=3)  # egg
    c.setFont('Body', 12)
    c.drawString(70, 120, 'Grown-up tip: count out loud together. Can your child spot which number comes next')
    c.drawString(70, 104, 'before they draw the line? Answer: a Stegosaurus, with plates on its back!')
    c.showPage(); c.save()

# ---- 3. maze (4-6) ----
def maze():
    c = canvas.Canvas(f'{OUT}/dino-maze.pdf', pagesize=letter)
    header(c, 'Help the Baby Dino Get Home', 'Find the path from the baby dinosaur to its nest.', 'Ages 4 to 6')
    cols, rows = 10, 12; cell = 44; mx = (W - cols*cell)/2; my = 120
    walls = {(x, y): [True]*4 for x in range(cols) for y in range(rows)}  # N E S W
    seen = set(); st = [(0, 0)]; seen.add((0, 0))
    dirs = [(0, 1, 0, 2), (1, 0, 1, 3), (0, -1, 2, 0), (-1, 0, 3, 1)]
    while st:
        x, y = st[-1]; nb = [(x+dx, y+dy, a, b) for dx, dy, a, b in dirs if 0 <= x+dx < cols and 0 <= y+dy < rows and (x+dx, y+dy) not in seen]
        if not nb: st.pop(); continue
        nx, ny, a, b = random.choice(nb); walls[(x, y)][a] = False; walls[(nx, ny)][b] = False; seen.add((nx, ny)); st.append((nx, ny))
    walls[(0, 0)][3] = False; walls[(cols-1, rows-1)][1] = False
    c.setStrokeColorRGB(*INK); c.setLineWidth(5); c.setLineCap(1)
    for (x, y), w in walls.items():
        X = mx + x*cell; Y = my + y*cell
        if w[0]: c.line(X, Y+cell, X+cell, Y+cell)
        if w[1]: c.line(X+cell, Y, X+cell, Y+cell)
        if w[2]: c.line(X, Y, X+cell, Y)
        if w[3]: c.line(X, Y, X, Y+cell)
    c.setFont('Body', 13); c.setFillColorRGB(*INK)
    c.drawRightString(mx-8, my+16, 'START')
    c.drawString(mx+cols*cell+8, my+rows*cell-28, 'NEST')
    # little egg at nest
    poly(c, to_pdf(R[11][1], mx+cols*cell+6, my+rows*cell+55, 0.45), lw=3)
    c.setFont('Body', 12)
    c.drawString(70, 86, 'Grown-up tip: trace with a finger first, then a crayon. Mazes build planning and patience.')
    c.showPage(); c.save()

# ---- 4. trace the lines (2-4) ----
def trace():
    c = canvas.Canvas(f'{OUT}/dino-trace-the-lines.pdf', pagesize=letter)
    header(c, 'Trace the Dino Tracks', 'Follow the dotted lines with a crayon, from the footprint to the egg.', 'Ages 2 to 4')
    rows = [('straight', lambda t: 0), ('waves', lambda t: 22*math.sin(t*4*math.pi)), ('zigzag', lambda t: 22*(1-abs((t*8) % 2 - 1)*2) ), ('hills', lambda t: -28*abs(math.sin(t*3*math.pi)))]
    for i, (_, f) in enumerate(rows):
        y = H - 190 - i*140; x1, x2 = 130, W - 130
        c.setStrokeColorRGB(*INK); c.setLineWidth(5); c.setDash(3, 9); c.setLineCap(1)
        p = c.beginPath(); p.moveTo(x1, y + f(0))
        for k in range(1, 121):
            t = k/120; p.lineTo(x1 + (x2-x1)*t, y + f(t))
        c.drawPath(p, stroke=1, fill=0); c.setDash()
        # footprint
        c.setFillColorRGB(*INK); c.circle(x1-34, y-4, 13, stroke=0, fill=1)
        for dx, dy in ((-12, 14), (0, 18), (12, 14)): c.circle(x1-34+dx, y-4+dy, 5, stroke=0, fill=1)
        poly(c, to_pdf(R[11][1], x2+6, y+336*0.55, 0.55), lw=3)
    c.setFont('Body', 12)
    c.drawString(70, 76, 'Grown-up tip: big arm movements first, then small ones. This builds the grip used for writing.')
    c.showPage(); c.save()

# ---- 5. word search (6-9) ----
def word_search():
    words = ['TREX', 'FOSSIL', 'EGG', 'JURASSIC', 'RAPTOR', 'STEGOSAURUS', 'TRICERATOPS', 'VOLCANO', 'CLAW', 'FERN', 'BONES', 'HERD']
    n = 13; g = [[None]*n for _ in range(n)]
    D = [(1, 0), (0, 1), (1, 1), (1, -1)]
    placed = []
    for w in sorted(words, key=len, reverse=True):
        for _ in range(400):
            dx, dy = random.choice(D); x = random.randrange(n); y = random.randrange(n)
            ex, ey = x + dx*(len(w)-1), y + dy*(len(w)-1)
            if not (0 <= ex < n and 0 <= ey < n): continue
            if all(g[y+dy*i][x+dx*i] in (None, ch) for i, ch in enumerate(w)):
                for i, ch in enumerate(w): g[y+dy*i][x+dx*i] = ch
                placed.append((w, x, y, dx, dy)); break
    for y in range(n):
        for x in range(n):
            if g[y][x] is None: g[y][x] = random.choice('ABCDEFGHIKLMNOPRSTUVWY')
    def draw(c, answers):
        cell = 34; gx = (W - n*cell)/2; gy = H - 130
        c.setFont('Body', 18)
        if answers:
            c.setStrokeColorRGB(1, 0.6, 0.2); c.setLineWidth(20); c.setLineCap(1)
            for w, x, y, dx, dy in placed:
                c.line(gx + x*cell + cell/2, gy - y*cell - cell/2 + 6, gx + (x+dx*(len(w)-1))*cell + cell/2, gy - (y+dy*(len(w)-1))*cell - cell/2 + 6)
        c.setFillColorRGB(*INK)
        for y in range(n):
            for x in range(n): c.drawCentredString(gx + x*cell + cell/2, gy - y*cell - cell/2, g[y][x])
        c.setFont('Head', 15); c.drawString(70, 175, 'Find these words:')
        c.setFont('Body', 13)
        for i, w in enumerate(sorted(words)):
            x = 70 + (i % 4)*125; y = 150 - (i//4)*20
            c.setLineWidth(1.2); c.rect(x, y-1, 10, 10, stroke=1, fill=0); c.drawString(x+16, y, w)
    c = canvas.Canvas(f'{OUT}/dino-word-search.pdf', pagesize=letter)
    header(c, 'Dino Word Search', 'Words go across, down and diagonally. Tick each one you find!', 'Ages 6 to 9')
    draw(c, False); c.showPage()
    header(c, 'Answers', 'For grown-ups (no peeking!)', 'Ages 6 to 9'); draw(c, True); c.showPage(); c.save()

# ---- 6. quiz (6-9) ----
QUIZ = [
 ('Which dinosaur had three horns on its face?', ['Triceratops', 'Stegosaurus', 'T. rex'], 0),
 ('Which dinosaur had big plates on its back?', ['Velociraptor', 'Stegosaurus', 'Brachiosaurus'], 1),
 ('Pterosaurs could fly. Were they dinosaurs?', ['Yes', 'No, flying reptiles', 'They were birds'], 1),
 ('About how long was a T. rex?', ['As long as a car', 'As long as a school bus', 'As long as a pencil'], 1),
 ('What do we call bones turned to stone?', ['Fossils', 'Crystals', 'Pebbles'], 0),
 ('What did a Brachiosaurus mostly eat?', ['Fish', 'Plants', 'Other dinosaurs'], 1),
 ('Which animals alive today are related to dinosaurs?', ['Birds', 'Cats', 'Fish'], 0),
 ('What is a scientist who studies fossils called?', ['A chef', 'A paleontologist', 'A pilot'], 1),
 ('Woolly mammoths lived during which time?', ['The Ice Age', 'The Jurassic', 'Last week'], 0),
 ('How did baby dinosaurs start life?', ['Hatching from eggs', 'Growing on trees', 'Falling from the sky'], 0),
]
def quiz():
    c = canvas.Canvas(f'{OUT}/dino-quiz.pdf', pagesize=letter)
    header(c, 'Big Dino Quiz', 'Circle the right answer. Score 1 point for each one you get right!', 'Ages 6 to 9')
    y = H - 130
    for i, (q, opts, _) in enumerate(QUIZ):
        c.setFont('Body', 13); c.setFillColorRGB(*INK); c.drawString(64, y, f'{i+1}. {q}')
        c.setFont('Body', 12)
        for j, o in enumerate(opts): c.drawString(90 + j*160, y-20, f'{"abc"[j]}) {o}')
        y -= 58
    c.setFont('Head', 15); c.drawString(64, y-6, 'My score: ______ / 10')
    c.showPage()
    header(c, 'Quiz Answers', 'For grown-ups', 'Ages 6 to 9')
    c.setFont('Body', 14); y = H - 140
    for i, (q, opts, a) in enumerate(QUIZ):
        c.drawString(80, y, f'{i+1}.  {"abc"[a]}) {opts[a]}'); y -= 30
    c.setFont('Body', 12)
    c.drawString(64, y-20, 'Grown-up tip: talk about the ones they missed. "Why do you think birds are related to dinosaurs?"')
    c.showPage(); c.save()

# ---- 7. free story sample (6-9) ----
def story():
    txt = [l for l in open('/home/claude/ch1.txt').read().split('\n') if l.strip()]
    title = txt[0]; paras = txt[2:]
    words = 0; keep = []
    for p in paras:
        if words + len(p.split()) > 780: break
        keep.append(p); words += len(p.split())
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import ParagraphStyle
    st = ParagraphStyle('b', fontName='Body', fontSize=13, leading=20, textColor='#1D2B4F', spaceAfter=8)
    h = ParagraphStyle('h', fontName='Head', fontSize=24, leading=28, textColor='#1D2B4F', spaceAfter=6)
    k = ParagraphStyle('k', fontName='Body', fontSize=11, leading=15, textColor='#5A6478')
    doc = SimpleDocTemplate(f'{OUT}/t-rex-tracking-trail-chapter-1.pdf', pagesize=letter, leftMargin=64, rightMargin=64, topMargin=56, bottomMargin=56,
                            title='The T-Rex Tracking Trail, Chapter 1 (free sample)', author='Jasper Fernley')
    esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
    flow = [Paragraph('The Dino-Quest Club, Book 1: free sample', k), Spacer(1, 6), Paragraph(esc(title), h), Spacer(1, 6)]
    flow += [Paragraph(esc(p), st) for p in keep]
    flow += [Spacer(1, 14), Paragraph('To be continued... Read what happens next in <b>The T-Rex Tracking Trail</b> by Jasper Fernley, on Kindle at Amazon.ca and Amazon.com. More free pages at kipjuniper.com.', k)]
    doc.build(flow)
    return keep, title

if __name__ == '__main__':
    colour_by_number(); dot_to_dot(); maze(); trace(); word_search(); quiz(); keep, t = story()
    import json; json.dump({'title': t, 'paras': keep}, open('/home/claude/story.json', 'w'))
    print(sorted(os.listdir(OUT)))
