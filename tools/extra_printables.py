"""Two one-page printables: free/friends-of-10.pdf and free/nine-times-finger-trick.pdf (needs reportlab)."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'free')
W, H = letter


def head(c, title, sub):
    c.setFont('Helvetica-Bold', 26); c.drawCentredString(W / 2, H - 70, title)
    c.setFont('Helvetica', 13); c.drawCentredString(W / 2, H - 94, sub)
    c.setFont('Helvetica', 10); c.drawCentredString(W / 2, 34, 'Free from Hazel & Jasper Books · kipjuniper.com')


c = canvas.Canvas(os.path.join(OUT, 'friends-of-10.pdf'), pagesize=letter)
head(c, 'Friends of 10', 'Write the friend that makes 10. Colour the ten dots to check.')
for i, n in enumerate([7, 4, 9, 2, 5, 8, 1, 6, 3, 10, 0]):
    y = H - 140 - i * 54
    c.setFont('Helvetica-Bold', 22); c.drawString(70, y, f'{n}  +  ______  =  10')
    for d in range(10):
        c.circle(300 + d * 25, y + 7, 9, fill=0)
c.save()

c = canvas.Canvas(os.path.join(OUT, 'nine-times-finger-trick.pdf'), pagesize=letter)
head(c, 'The 9 times finger trick', 'Hold up 10 fingers. Count from the left. Bend the finger for your number.')
c.setFont('Helvetica', 12)
c.drawCentredString(W / 2, H - 116, 'Fingers before the bent one are the tens. Fingers after it are the ones.')
c.setFont('Helvetica-Bold', 20)
for i, n in enumerate([3, 7, 1, 9, 4, 6, 2, 8, 10, 5]):
    y = H - 165 - i * 56
    c.drawString(60, y, f'{n} x 9')
    c.setFont('Helvetica', 14); c.drawString(150, y, 'tens ______    ones ______    answer ______'); c.setFont('Helvetica-Bold', 20)
c.save()
print('made 2 printables')
