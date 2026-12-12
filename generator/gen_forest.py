"""Draws five seamless layers of pine trees (back tall and hazy, front low and dark).
Output: src/img/forest-l1.svg .. forest-l5.svg  (each 2400 x 600, tiles left to right)."""
import random, os
W, H = 2400, 600
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'img')

def pine(cx, base, h, w, rnd):
    """Return (left_half_pts, right_half_pts) outline from the top down, plus trunk."""
    n = rnd.randint(8, 12)
    top = base - h
    R, L = [(cx, top)], [(cx, top)]
    for side, pts in ((1, R), (-1, L)):
        for i in range(1, n + 1):
            t = i / n
            y = top + h * 0.93 * t
            hw = (w / 2) * (0.14 + 0.86 * t ** 0.92) * rnd.uniform(0.9, 1.08)
            droop = h / n * rnd.uniform(0.28, 0.5)
            tip = (cx + side * hw, y + droop)
            mid = (cx + side * hw * rnd.uniform(0.7, 0.8), y + droop * rnd.uniform(0.1, 0.4))   # ragged tuft
            notch = (cx + side * hw * rnd.uniform(0.26, 0.4), y - h / n * rnd.uniform(0.05, 0.2))
            pts += [mid, tip, notch] if i < n else [mid, tip]
    return L, R

def path(pts):
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'

def layer(idx, seed, count, hmin, hmax, wr, top_col, bot_col, shade, trunk):
    rnd = random.Random(seed)
    body, dark = [], []
    trees = []
    for i in range(count):
        x = (i + rnd.uniform(-.35, .35)) * W / count
        h = rnd.uniform(hmin, hmax)
        trees.append((x, h, h * rnd.uniform(*wr), rnd.randint(0, 10**9)))
    for x, h, w, ts in trees:
        for dx in (0, -W, W):
            cx = x + dx
            if cx + w < -10 or cx - w > W + 10:
                continue
            L, R = pine(cx, H - 8, h, w, random.Random(ts))   # same seed for the wrapped copy, so the seam matches
            tw = max(3, w * 0.05)
            outline = L[::-1] + R[1:]
            body.append(path(outline + [(cx + tw, H), (cx - tw, H)]))
            dark.append(path(R + [(cx + tw, H), (cx, H)]))
    gid = f'g{idx}'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="xMidYMax slice">
<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top_col}"/><stop offset="1" stop-color="{bot_col}"/></linearGradient></defs>
<path fill="url(#{gid})" d="{''.join(body)}"/>
<path fill="{shade[0]}" fill-opacity="{shade[1]}" d="{''.join(dark)}"/>
<rect x="0" y="{H-14}" width="{W}" height="14" fill="{bot_col}"/>
</svg>'''

SPECS = [  # idx, seed, count, hmin, hmax, width ratio, top, bottom, shade, trunk
    (1, 11, 17, 330, 430, (.40, .50), '#a9c2b2', '#d6dfc8', ('#5c7f72', .2), ''),
    (2, 22, 19, 290, 380, (.42, .52), '#80a690', '#a6bfa6', ('#2d5444', .22), ''),
    (3, 33, 21, 230, 320, (.42, .54), '#56826b', '#719680', ('#183629', .25), ''),
    (4, 44, 22, 210, 300, (.44, .56), '#2f5f4a', '#3d6e57', ('#0c2018', .3), ''),
    (5, 55, 20, 140, 220, (.46, .58), '#173a2a', '#0f2a1d', ('#040d08', .35), ''),
]
if __name__ == '__main__':
    for s in SPECS:
        svg = layer(*s)
        with open(os.path.join(OUT, f'forest-l{s[0]}.svg'), 'w') as f:
            f.write(svg)
        print(s[0], len(svg) // 1024, 'KB')
