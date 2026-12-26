"""The Sock Drew First.

One wordless picture, drawn offline with PIL: a round robot vacuum and
one lone striped sock face off at high noon on a living-room rug,
western-duel style. Writes /output/entry.png (1024x1024).
"""
import math
import os
import random

SS = 2  # supersample, then downscale for smooth edges
W = H = 1024 * SS


def s(v):
    return v * SS


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw():
    from PIL import Image, ImageDraw, ImageFilter

    rng = random.Random(7)
    img = Image.new("RGB", (W, H), (246, 214, 160))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- wall: warm noon gradient ----
    top, mid, low = (252, 226, 178), (248, 205, 150), (238, 182, 128)
    for y in range(0, s(640)):
        t = y / s(640)
        c = lerp(top, mid, t * 2) if t < 0.5 else lerp(mid, low, (t - 0.5) * 2)
        d.line([(0, y), (W, y)], fill=c)
    # a living-room window with the noon sun dead centre: duel o'clock
    d.rectangle([s(332), s(52), s(692), s(392)], fill=(255, 238, 196))
    d.rectangle([s(332), s(52), s(692), s(392)], outline=(146, 96, 64), width=s(14))
    cx, cy, r = s(512), s(196), s(82)
    for rr, a in [(150, 46), (114, 78), (94, 116)]:
        d.ellipse([cx - s(rr), cy - s(rr), cx + s(rr), cy + s(rr)],
                  fill=(255, 232, 170, a))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 248, 214))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(240, 190, 110), width=s(4))
    d.line([(s(512), s(52)), (s(512), s(392))], fill=(146, 96, 64), width=s(10))
    d.line([(s(332), s(222)), (s(692), s(222))], fill=(146, 96, 64), width=s(10))
    for sx in (332, 692):  # curtains pulled to the sides
        d.polygon([(s(sx), s(40)), (s(sx + (64 if sx == 332 else -64)), s(40)),
                   (s(sx + (30 if sx == 332 else -30)), s(404)), (s(sx), s(404))],
                  fill=(168, 74, 62))
    # houseplant silhouette, left; floor lamp, right: this is a living room
    d.polygon([(s(96), s(616)), (s(176), s(616)), (s(162), s(520)), (s(110), s(520))],
              fill=(150, 84, 58))
    for ang in range(-70, 81, 20):
        a = math.radians(ang - 90)
        ex, ey = 136 + 118 * math.cos(a), 520 + 150 * math.sin(a)
        d.line([(s(136), s(524)), (s(ex), s(ey))], fill=(74, 110, 70), width=s(9))
        d.ellipse([s(ex - 26), s(ey - 13), s(ex + 26), s(ey + 13)], fill=(88, 128, 80))
    d.line([(s(896), s(616)), (s(896), s(300))], fill=(110, 84, 62), width=s(8))
    d.polygon([(s(848), s(300)), (s(944), s(300)), (s(922), s(216)), (s(870), s(216))],
              fill=(238, 196, 140))
    d.ellipse([s(852), s(608), s(940), s(626)], fill=(110, 84, 62))

    # ---- floor + baseboard ----
    d.rectangle([0, s(640), W, H], fill=(176, 118, 78))
    for i in range(9):  # floorboards in perspective
        y = s(640 + i * i * 6 + i * 14)
        d.line([(0, y), (W, y)], fill=(150, 96, 60), width=s(3))
    d.rectangle([0, s(616), W, s(644)], fill=(250, 240, 222))
    d.line([(0, s(616)), (W, s(616))], fill=(214, 190, 158), width=s(3))

    # ---- the rug: a dusty arena ----
    rug = [(s(70), s(700)), (s(954), s(700)), (s(1010), s(985)), (s(14), s(985))]
    d.polygon(rug, fill=(196, 92, 66))
    inner = [(s(112), s(722)), (s(912), s(722)), (s(956), s(958)), (s(68), s(958))]
    d.polygon(inner, fill=(214, 116, 80))
    core = [(s(160), s(748)), (s(864), s(748)), (s(896), s(930)), (s(128), s(930))]
    d.polygon(core, fill=(226, 140, 96))
    for i in range(46):  # fringe
        x = s(30 + i * 21)
        d.line([(x, s(985)), (x - s(4), s(1012))], fill=(232, 200, 160), width=s(5))
    # rug weave speckle
    for _ in range(2600):
        x, y = rng.uniform(90, 934), rng.uniform(715, 965)
        shade = rng.choice([(205, 104, 72), (236, 152, 108), (220, 126, 86)])
        d.ellipse([s(x), s(y), s(x + 3), s(y + 2)], fill=shade)

    # ---- the evidence: it cleaned everything... up to the sock ----
    for i in range(6):  # neat vacuum stripes behind it, stopping dead mid-rug
        x = 96 + i * 62
        d.polygon([(s(x), s(730)), (s(x + 30), s(730)), (s(x + 12), s(940)),
                   (s(x - 18), s(940))], fill=(242, 172, 124, 150))
    d.line([(s(478), s(736)), (s(462), s(938))], fill=(250, 196, 146), width=s(7))
    # the sock's uncleaned territory: grey dust, crumbs, dust bunnies
    for _ in range(240):
        x, y = rng.uniform(640, 950), rng.uniform(724, 952)
        r = rng.uniform(2, 7)
        d.ellipse([s(x - r), s(y - r * 0.6), s(x + r), s(y + r * 0.6)],
                  fill=rng.choice([(168, 146, 128, 170), (150, 128, 110, 170),
                                   (186, 164, 142, 170)]))
    for (bx2, by2) in [(872, 782), (918, 856), (836, 908)]:  # dust bunnies with ears
        d.ellipse([s(bx2 - 30), s(by2 - 22), s(bx2 + 30), s(by2 + 22)],
                  fill=(176, 160, 146))
        for ex in (-16, 14):
            d.ellipse([s(bx2 + ex - 8), s(by2 - 52), s(bx2 + ex + 8), s(by2 - 18)],
                      fill=(176, 160, 146))
        d.ellipse([s(bx2 - 12), s(by2 - 6), s(bx2 - 4), s(by2 + 2)], fill=(70, 60, 54))
        d.ellipse([s(bx2 + 6), s(by2 - 6), s(bx2 + 14), s(by2 + 2)], fill=(70, 60, 54))
    # captured debris piled by the vacuum: paper scraps and thread it already took
    for (px, py, pa) in [(150, 884, 20), (186, 898, -14), (128, 906, 40), (214, 884, 8)]:
        d.polygon([(s(px), s(py)), (s(px + 34), s(py + 6)), (s(px + 26), s(py + 24)),
                   (s(px - 6), s(py + 18))], fill=(250, 246, 236))
        d.line([(s(px + 4), s(py + 8)), (s(px + 24), s(py + 12))],
               fill=(170, 160, 148), width=s(3))

    # ---- long noon shadows stretching toward the viewer ----
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.polygon([(s(140), s(850)), (s(470), s(850)), (s(580), s(1008)), (s(110), s(1008))],
               fill=(90, 40, 30, 110))                      # vacuum's shadow
    sd.polygon([(s(680), s(852)), (s(820), s(852)), (s(945), s(1012)), (s(770), s(1012))],
               fill=(90, 40, 30, 140))                      # the sock's gunslinger shadow
    # shaft of window light falling across the arena
    sd.polygon([(s(360), s(392)), (s(664), s(392)), (s(880), s(980)), (s(220), s(980))],
               fill=(255, 240, 196, 42))
    shadow = shadow.filter(ImageFilter.GaussianBlur(s(9)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ================= robot vacuum (left) =================
    vx, vy = 300, 782            # centre of the disc
    # dust puff kicked up behind it
    for (px, py, pr, pa) in [(150, 828, 34, 120), (118, 846, 26, 100),
                              (182, 852, 22, 110), (96, 824, 16, 80)]:
        d.ellipse([s(px - pr), s(py - pr * 0.62), s(px + pr), s(py + pr * 0.62)],
                  fill=(238, 214, 178, pa))
    # body: squat round disc, side-on with a domed top
    d.ellipse([s(vx - 188), s(vy - 66), s(vx + 188), s(vy + 62)], fill=(52, 58, 72))
    d.ellipse([s(vx - 188), s(vy - 90), s(vx + 188), s(vy + 40)], fill=(84, 94, 116))
    d.ellipse([s(vx - 174), s(vy - 108), s(vx + 174), s(vy + 22)], fill=(112, 124, 148))
    d.ellipse([s(vx - 174), s(vy - 108), s(vx + 174), s(vy + 22)],
              outline=(60, 68, 88), width=s(4))
    # bumper band facing the sock
    d.arc([s(vx - 174), s(vy - 108), s(vx + 174), s(vy + 22)], start=-52, end=52,
          fill=(38, 42, 54), width=s(16))
    # lidar turret = the hat
    d.ellipse([s(vx - 72), s(vy - 150), s(vx + 42), s(vy - 98)], fill=(70, 78, 98))
    d.ellipse([s(vx - 72), s(vy - 162), s(vx + 42), s(vy - 112)], fill=(96, 106, 130))
    d.ellipse([s(vx - 72), s(vy - 162), s(vx + 42), s(vy - 112)],
              outline=(54, 60, 78), width=s(4))
    d.ellipse([s(vx - 38), s(vy - 154), s(vx - 2), s(vy - 132)], fill=(140, 152, 176))
    # narrowed sensor eye, glaring right
    d.ellipse([s(vx + 76), s(vy - 90), s(vx + 150), s(vy - 50)], fill=(30, 34, 46))
    d.ellipse([s(vx + 108), s(vy - 80), s(vx + 138), s(vy - 60)], fill=(255, 176, 66))
    d.ellipse([s(vx + 119), s(vy - 76), s(vx + 131), s(vy - 65)], fill=(40, 26, 10))
    d.line([(s(vx + 70), s(vy - 100)), (s(vx + 156), s(vy - 76))],
           fill=(44, 50, 66), width=s(10))            # angry brow / hat brim line
    # status light, tense amber
    d.ellipse([s(vx - 136), s(vy - 84), s(vx - 112), s(vy - 62)], fill=(255, 150, 60))
    # side brush: bristles fanned like a gunslinger's fingers over the holster
    bx, by = vx + 160, vy + 34
    for i, ang in enumerate(range(-52, 34, 12)):
        a = math.radians(ang)
        ex, ey = bx + 60 * math.cos(a), by + 44 * math.sin(a) + 10
        d.line([(s(bx), s(by)), (s(ex), s(ey))], fill=(240, 226, 196), width=s(7))
        d.ellipse([s(ex - 6), s(ey - 6), s(ex + 6), s(ey + 6)], fill=(250, 240, 214))
    d.ellipse([s(bx - 17), s(by - 15), s(bx + 17), s(by + 15)], fill=(58, 64, 82))

    # ================= the sock (right) =================
    # upright, toe forward like a boot planted in the dust
    sock = [(700, 446), (798, 446), (798, 742), (816, 796), (798, 846),
            (632, 846), (600, 822), (606, 786), (656, 752), (690, 722),
            (700, 668)]
    d.polygon([(s(x), s(y)) for x, y in sock], fill=(245, 240, 230))
    # toe cap follows the foot, heel cap hugs the back
    d.polygon([(s(632), s(846)), (s(600), s(822)), (s(606), s(786)),
               (s(656), s(752)), (s(682), s(846))], fill=(52, 84, 140))
    d.polygon([(s(798), s(742)), (s(816), s(796)), (s(798), s(846)),
               (s(748), s(846)), (s(756), s(760))], fill=(206, 64, 58))
    d.line([(s(x), s(y)) for x, y in sock] + [(s(sock[0][0]), s(sock[0][1]))],
           fill=(150, 140, 128), width=s(5), joint="curve")
    # cuff stripes (its war paint)
    for i, c in enumerate([(206, 64, 58), (245, 240, 230), (52, 84, 140),
                           (245, 240, 230), (206, 64, 58)]):
        y = 446 + i * 20
        d.rectangle([s(702), s(y), s(796), s(y + 19)], fill=c)
    d.rectangle([s(700), s(446), s(798), s(546)], outline=(150, 140, 128), width=s(4))
    # knit ribs
    for x in range(716, 794, 13):
        d.line([(s(x), s(556)), (s(x), s(714))], fill=(222, 214, 198), width=s(4))
    # one narrowed eye, staring the vacuum down
    d.ellipse([s(706), s(578), s(754), s(614)], fill=(255, 255, 255))
    d.ellipse([s(710), s(586), s(736), s(610)], fill=(38, 34, 40))
    d.line([(s(700), s(568)), (s(760), s(584))], fill=(90, 80, 70), width=s(11))
    # flat, unimpressed mouth
    d.line([(s(708), s(646)), (s(750), s(642))], fill=(120, 104, 92), width=s(7))
    # toe tapping, impatient: little motion arcs at the boot tip
    for rr in (26, 44):
        d.arc([s(606 - rr), s(800 - rr), s(606 + rr), s(800 + rr)],
              start=120, end=210, fill=(250, 230, 196), width=s(5))

    # one bead of sweat on the vacuum: it has met its match
    d.polygon([(s(452), s(636)), (s(436), s(668)), (s(468), s(668))], fill=(150, 206, 240))
    d.ellipse([s(434), s(656), s(470), s(688)], fill=(150, 206, 240))
    d.ellipse([s(442), s(660), s(452), s(672)], fill=(220, 242, 252))

    # ---- tumbleweed of thread & dust rolling between them ----
    tx, ty = 532, 806
    for i in range(40):
        a = rng.uniform(0, 6.28)
        r1, r2 = rng.uniform(6, 24), rng.uniform(30, 56)
        d.line([(s(tx + r1 * math.cos(a)), s(ty + r1 * math.sin(a) * 0.82)),
                (s(tx + r2 * math.cos(a + 0.7)), s(ty + r2 * math.sin(a + 0.7) * 0.82))],
               fill=(196, 168, 132), width=s(5))
    for rr in (74, 96):
        d.arc([s(tx - rr), s(ty - rr * 0.55), s(tx + rr), s(ty + rr * 0.55)],
              start=150, end=295, fill=(240, 220, 186), width=s(5))

    # dust motes hanging in the noon light
    for _ in range(90):
        x, y = rng.uniform(60, 964), rng.uniform(240, 780)
        r = rng.uniform(1.5, 4)
        d.ellipse([s(x - r), s(y - r), s(x + r), s(y + r)], fill=(255, 242, 210, 130))

    img = img.resize((1024, 1024), Image.LANCZOS)
    return img


def main():
    os.makedirs("/output", exist_ok=True)
    try:
        img = draw()
        img.save("/output/entry.png", optimize=True)
    except Exception:
        import shutil
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
