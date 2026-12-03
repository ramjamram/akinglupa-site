#!/usr/bin/env python3
"""Draws the original homepage illustration (assets/img/hero.svg):
a Filipino family walking a path through cultivated land toward a simple raised house,
with coconut palms and banana plants. No text inside the picture."""
import math, os

W, H = 1200, 760
out = []
a = out.append

SKIN = ["#8A5A3C", "#7A4E33", "#93633F", "#845436"]
HAIR = "#2B1D16"

def leg(x1, y1, x2, y2, w, col):
    a('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (x1, y1, x2, y2, col, w))

def person(x, yb, h, top, bottom, skin, dress=False, swing=1.0, hand_to=None):
    """Side/three-quarter walking figure facing right. Returns (front hand, back hand)."""
    hip = yb - h * 0.47
    sh = yb - h * 0.80
    lw = h * 0.085
    st = h * 0.13 * swing
    # back leg then front leg
    leg(x, hip, x - st, yb, lw, skin if dress else bottom)
    leg(x, hip, x + st, yb, lw, skin if dress else bottom)
    # feet
    a('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (x - st + h*0.02, yb, h*0.05, h*0.022, "#3B2A20"))
    a('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (x + st + h*0.03, yb, h*0.05, h*0.022, "#3B2A20"))
    tw = h * 0.25
    if dress:
        a('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f L%.1f %.1f Q%.1f %.1f %.1f %.1f L%.1f %.1f Q%.1f %.1f %.1f %.1f Z" fill="%s"/>' % (
            x - tw*0.45, sh, x - tw*0.55, sh - h*0.04, x, sh - h*0.045,
            x + tw*0.45, sh,
            x + tw*0.75, yb - h*0.25, x + tw*0.70, yb - h*0.20,
            x - tw*0.70, yb - h*0.20, x - tw*0.75, yb - h*0.25, x - tw*0.45, sh, top))
    else:
        a('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (x - tw/2, sh - h*0.04, tw, h*0.40, tw*0.35, top))
        a('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (x - tw/2, hip - h*0.05, tw, h*0.10, tw*0.3, bottom))
    # neck + head
    hr = h * 0.105
    hy = sh - h*0.04 - hr*1.05
    a('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (x - hr*0.3, hy + hr*0.6, hr*0.6, hr*0.7, skin))
    a('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x + hr*0.1, hy, hr, skin))
    a('<path d="M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f Q%.1f %.1f %.1f %.1f Z" fill="%s"/>' % (
        x - hr*0.95, hy + hr*0.25, hr*1.02, hr*1.02, x + hr*1.0, hy - hr*0.15, x + hr*0.2, hy - hr*0.35, x - hr*0.95, hy + hr*0.25, HAIR))
    # arms
    aw = h * 0.07
    sx, sy = x, sh + h*0.02
    back = (x - h*0.12*swing, sy + h*0.28)
    front = (x + h*0.13*swing, sy + h*0.27)
    if hand_to:
        front = hand_to
    leg(sx, sy, back[0], back[1], aw, top if not dress else skin)
    leg(sx, sy, front[0], front[1], aw, skin)
    return front, back

# ---------------- canvas ----------------
a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-labelledby="t">' % (W, H))
a('<title id="t">A Filipino family walking a path through their planted land toward a simple raised house among coconut and banana trees</title>')
a('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBEFD6"/><stop offset="1" stop-color="#F6D9A7"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#F6C761" stop-opacity=".55"/><stop offset="1" stop-color="#F6C761" stop-opacity="0"/></radialGradient>
<linearGradient id="field" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9CBD7C"/><stop offset="1" stop-color="#86AC69"/></linearGradient>
<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A5038"/><stop offset="1" stop-color="#5E3B28"/></linearGradient>
<linearGradient id="path" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#E3C79B"/><stop offset="1" stop-color="#D9BB8A"/></linearGradient>
</defs>''')
a('<rect width="%d" height="%d" fill="url(#sky)"/>' % (W, H))
a('<circle cx="905" cy="250" r="190" fill="url(#glow)"/>')
a('<circle cx="905" cy="250" r="66" fill="#F1B444"/>')
# distant hills
a('<path d="M0 360 C140 300 260 318 380 340 C520 290 640 300 760 332 C880 300 1020 296 1200 338 V480 H0Z" fill="#C8D4A0"/>')
a('<path d="M0 400 C160 360 300 372 440 392 C600 356 760 366 900 392 C1020 372 1110 370 1200 384 V500 H0Z" fill="#AFC48B"/>')
# main field
a('<path d="M0 440 C220 412 420 418 620 432 C820 446 1000 420 1200 430 V760 H0Z" fill="url(#field)"/>')

# ---- palms (behind house) ----
def palm(bx, by, h, lean, s=1.0):
    tx = bx + lean
    ty = by - h
    a('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="#7A5A3A" stroke-width="%.1f" fill="none" stroke-linecap="round"/>' % (bx, by, bx + lean*0.2, by - h*0.55, tx, ty, 12*s))
    for ang, ln in ((-160, 120), (-130, 135), (-95, 105), (-60, 130), (-25, 118), (10, 95), (180, 95)):
        r = math.radians(ang)
        ex, ey = tx + math.cos(r)*ln*s, ty + math.sin(r)*ln*s*0.75 + 40*s
        mx, my = tx + math.cos(r)*ln*s*0.5, ty + math.sin(r)*ln*s*0.6 - 18*s
        a('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f Z" fill="#4E7A43"/>' % (tx, ty, mx, my - 10*s, ex, ey, mx + 6*s, my + 14*s, tx, ty + 6*s))
    a('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#6B4E2E"/>' % (tx - 6*s, ty + 10*s, 7*s))
    a('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#6B4E2E"/>' % (tx + 6*s, ty + 12*s, 7*s))

palm(1040, 448, 300, 40, 1.0)
palm(700, 440, 250, -30, 0.85)
palm(160, 452, 330, 30, 1.05)

# ---- house (bahay kubo on stilts) ----
hx, hy = 780, 430  # floor level left x, ground y
a('<g>')
for sx in (hx + 10, hx + 70, hx + 150, hx + 220):
    a('<rect x="%d" y="%d" width="10" height="46" fill="#6B4430"/>' % (sx, hy - 46))
a('<rect x="%d" y="%d" width="244" height="12" rx="3" fill="#7A5038"/>' % (hx - 2, hy - 58))
a('<rect x="%d" y="%d" width="236" height="96" fill="#D8B479"/>' % (hx + 2, hy - 154))
for i in range(0, 236, 12):
    a('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#C59A5C" stroke-width="2"/>' % (hx + 4 + i, hy - 152, hx + 4 + i, hy - 60))
a('<rect x="%d" y="%d" width="52" height="40" rx="3" fill="#6B4430"/>' % (hx + 30, hy - 130))
a('<rect x="%d" y="%d" width="44" height="74" rx="3" fill="#5A3826"/>' % (hx + 150, hy - 132))
a('<path d="M%d %d L%d %d L%d %d L%d %d Z" fill="#A87A41"/>' % (hx - 34, hy - 150, hx + 60, hy - 236, hx + 190, hy - 236, hx + 272, hy - 150))
a('<path d="M%d %d L%d %d L%d %d L%d %d Z" fill="#94683A"/>' % (hx - 34, hy - 150, hx + 272, hy - 150, hx + 264, hy - 140, hx - 26, hy - 140))
for i in range(0, 300, 18):
    a('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#8E6234" stroke-width="2" opacity=".6"/>' % (hx - 20 + i, hy - 150, hx + 56 + i*0.45, hy - 232))
# steps
for k in range(4):
    a('<rect x="%d" y="%d" width="34" height="5" fill="#6B4430"/>' % (hx + 156, hy - 56 + k*14))
a('</g>')

# banana plants
def banana(bx, by, s):
    a('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="5" fill="#6F8F45"/>' % (bx - 6*s, by - 90*s, 12*s, 90*s))
    for ang in (-150, -115, -70, -35):
        r = math.radians(ang)
        ex, ey = bx + math.cos(r)*95*s, by - 88*s + math.sin(r)*70*s
        a('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f Z" fill="#6E9B57"/>' % (
            bx, by - 85*s, (bx+ex)/2 - 14*s, (by-85*s+ey)/2 - 22*s, ex, ey, (bx+ex)/2 + 14*s, (by-85*s+ey)/2 + 12*s, bx, by - 78*s))
banana(1080, 470, 0.9)
banana(640, 455, 0.75)
banana(1150, 486, 0.7)

# ---- cultivated plots (foreground) ----
a('<path d="M0 520 C180 500 340 506 470 522 L360 760 H0Z" fill="url(#soil)"/>')
a('<path d="M640 500 C820 488 1000 494 1200 506 V760 H700Z" fill="url(#soil)"/>')
for i in range(7):
    y0 = 540 + i*32
    a('<path d="M0 %d C120 %d 260 %d %d %d" stroke="#4E3022" stroke-width="5" fill="none" opacity=".55"/>' % (y0, y0 - 14, y0 - 10, 440 - i*14, y0 - 2))
    for j in range(8):
        cx = 30 + j*48 - i*3
        if cx < 420 - i*16:
            a('<path d="M%d %d q-7 -14 0 -22 q7 8 0 22z" fill="#86B266"/>' % (cx, y0 - 8 - (j % 2)*2))
for i in range(7):
    y0 = 528 + i*34
    a('<path d="M%d %d C860 %d 1040 %d 1200 %d" stroke="#4E3022" stroke-width="5" fill="none" opacity=".55"/>' % (700 + i*8, y0, y0 - 10, y0 - 6, y0))
    for j in range(9):
        cx = 740 + i*8 + j*52
        a('<circle cx="%d" cy="%d" r="7" fill="#7FAE5E"/>' % (cx, y0 - 8))
        a('<circle cx="%d" cy="%d" r="5" fill="#9CC77A"/>' % (cx - 5, y0 - 12))

# ---- path winding to the house ----
a('<path d="M300 760 C380 680 470 620 560 584 C650 548 760 500 836 436 L874 436 C820 506 720 566 640 606 C560 646 520 700 520 760 Z" fill="url(#path)"/>')
a('<path d="M330 760 C410 690 490 634 580 596" stroke="#CDAE7C" stroke-width="3" fill="none" opacity=".7"/>')

# ---- the family, walking toward the house ----
# father (front, leading), older child, mother holding small child's hand
person(610, 588, 150, "#3F6B3A", "#3B2A20", SKIN[0], swing=1.0)
person(548, 612, 104, "#3E7C7A", "#2F3A44", SKIN[2], swing=0.9)
fh, _ = person(474, 640, 140, "#B5523B", "#B5523B", SKIN[1], dress=True, swing=0.8, hand_to=(506, 612))
person(518, 652, 78, "#E0A526", "#4A5A6A", SKIN[3], swing=1.1)
# small child's raised arm joining mother's hand
leg(518, 590, 506, 612, 6, SKIN[3])

# foreground leaves for depth
a('<path d="M0 760 C30 690 90 660 150 650 C110 690 80 730 70 760Z" fill="#3F6B3A"/>')
a('<path d="M0 700 C40 676 90 674 120 690 C80 700 40 720 0 740Z" fill="#4E7A43"/>')
a('<path d="M1200 760 C1170 700 1120 670 1060 662 C1100 700 1130 735 1135 760Z" fill="#3F6B3A"/>')
a('</svg>')

dst = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "img", "hero.svg")
with open(dst, "w") as f:
    f.write("\n".join(out))
print("wrote", dst, os.path.getsize(dst), "bytes")
