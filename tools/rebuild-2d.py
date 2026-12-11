"""Rebuild v3 renderer. Pose table diambil dari tools/rebuild-2d.py di repo.
Bentuk baru: limb tapered mulus, pelvis celana mengikuti kaki, siluet kepala profil (hidung menyatu),
tangan mitten+ibu jari, sepatu bersiluet. """
from PIL import Image, ImageDraw
import os, math, tempfile

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'media', '2d')
os.makedirs(OUT, exist_ok=True)
S = 2
W, H = 760, 1080
HR = 140

FB = dict(head=(380,228), shoC=(380,392), hipC=(380,580), shL=(288,400), shR=(472,400),
          elL=(240,498), haL=(222,605), elR=(520,498), haR=(538,605),
          hipL=(332,585), hipR=(428,585), knL=(322,738), ftL=(315,872), knR=(438,738), ftR=(445,872))
SB = dict(head=(395,228), shoC=(368,392), hipC=(362,582), shN=(405,400), shF=(325,400),
          elN=(478,505), haN=(492,612), elF=(260,505), haF=(246,612),
          hipN=(384,588), hipF=(340,588), knN=(394,740), ftN=(402,876), knF=(335,740), ftF=(318,876))

POSES = [
 ('01_samping_lempar.png','side', dict(shoC=(352,395), hipC=(365,585), head=(378,232),
    elN=(252,335), haN=(185,205), elF=(392,462), haF=(482,480),
    knN=(432,725), ftN=(478,868), knF=(298,735), ftF=(222,872)), dict(mouth='grin'), 'ball'),
 ('02_depan_loncat-satu-kaki.png','front', dict(head=(380,218),
    elL=(248,448), haL=(168,438), elR=(512,448), haR=(598,462),
    knR=(458,692), ftR=(528,762)), dict(mouth='open', brow='raised'), None),
 ('03_samping_lesu.png','side', dict(head=(432,275), shoC=(378,425),
    elN=(468,542), haN=(480,650), elF=(270,538), haF=(258,645),
    ftN=(414,876), ftF=(296,876)), dict(mouth='flat', eye='down', brow='sad'), None),
 ('04_samping_tendang.png','side', dict(shoC=(348,398), head=(368,228),
    knN=(502,562), ftN=(630,568), elN=(332,462), haN=(285,405), elF=(408,468), haF=(480,445)),
    dict(mouth='grin', brow='angry'), None),
 ('05_samping_angkat-tinggi.png','side', dict(head=(395,208),
    elN=(508,322), haN=(575,148), elF=(282,278), haF=(218,152),
    knN=(388,740), ftN=(394,886), knF=(344,740), ftF=(346,886)), dict(mouth='open', brow='raised'), None),
 ('06_samping_ketawa.png','side', dict(head=(368,202),
    elN=(440,518), haN=(408,595), elF=(298,508), haF=(268,615),
    knN=(412,735), ftN=(448,872), knF=(322,745), ftF=(282,876)), dict(mouth='laugh', eye='happy'), None),
 ('07_depan_pahlawan.png','front', dict(elR=(525,325), haR=(562,198),
    knL=(282,728), ftL=(262,872), knR=(478,728), ftR=(502,872)), dict(mouth='grin'), None),
 ('08_depan_otot.png','front', dict(elL=(196,500), haL=(230,368), elR=(564,500), haR=(530,368),
    knL=(292,733), ftL=(282,872), knR=(468,733), ftR=(482,872)), dict(mouth='grin'), None),
 ('09_samping_terbang.png','side', dict(head=(492,332), shoC=(408,392), hipC=(238,458),
    shN=(428,398), shF=(388,408), elN=(332,318), haN=(212,270), elF=(322,432), haF=(208,408),
    hipN=(254,462), hipF=(224,478), knN=(148,494), ftN=(48,526), knF=(158,436), ftF=(62,450)),
    dict(mouth='laugh'), None),
 ('10_depan_lambaikan-tangan.png','front', dict(elR=(532,300), haR=(605,198),
    knL=(338,738), ftL=(335,872), knR=(422,738), ftR=(428,872)), dict(mouth='smile'), None),
 ('11_depan_malu.png','front', dict(head=(368,245),
    elL=(278,482), haL=(346,518), elR=(482,482), haR=(420,522),
    knL=(345,738), ftL=(338,872), knR=(415,738), ftR=(426,872)), dict(mouth='smile', brow='sad'), None),
 ('12_samping_seluncur.png','side', dict(hipC=(330,665), shoC=(355,475), head=(392,315),
    knN=(470,728), ftN=(585,805), knF=(290,700), ftF=(230,818),
    shN=(398,488), elN=(502,482), haN=(592,402), elF=(268,490), haF=(185,475)), dict(mouth='open', brow='raised'), None),
 ('13_depan_lompat.png','front', dict(head=(380,202),
    elL=(232,315), haL=(150,205), elR=(528,315), haR=(615,212),
    knL=(315,700), ftL=(348,815), knR=(450,700), ftR=(418,822)), dict(mouth='laugh'), None),
 ('14_depan_tangan-di-pinggang.png','front', dict(elL=(202,485), haL=(318,582), elR=(558,485), haR=(444,584),
    knL=(298,733), ftL=(286,872), knR=(462,733), ftR=(480,872)), dict(mouth='smile'), None),
 ('15_depan_disko.png','front', dict(head=(400,212),
    elL=(205,328), haL=(118,232), elR=(545,505), haR=(612,608),
    knL=(332,730), ftL=(295,872), knR=(432,735), ftR=(480,872)), dict(mouth='laugh', eye='happy'), None),
 ('16_samping_tunjuk.png','side', dict(head=(405,222),
    elN=(488,392), haN=(590,388), elF=(298,505), haF=(274,612),
    knN=(420,735), ftN=(465,872), knF=(322,740), ftF=(280,876)), dict(mouth='smile'), None),
 ('17_samping_hormat.png','side', dict(head=(395,212),
    elN=(478,338), haN=(502,208), elF=(262,512), haF=(252,615),
    knN=(390,740), ftN=(396,882), knF=(342,740), ftF=(344,882)), dict(mouth='flat'), None),
 ('18_samping_lari.png','side', dict(shoC=(398,402), hipC=(358,582), head=(432,228),
    knN=(502,602), ftN=(482,762), knF=(272,688), ftF=(182,818),
    elN=(288,485), haN=(248,438), elF=(452,475), haF=(512,445)), dict(mouth='grin', brow='angry'), None),
 ('19_samping_lunge.png','side', dict(shoC=(368,395), hipC=(355,592), head=(395,225),
    knN=(485,595), ftN=(490,880), knF=(246,705), ftF=(160,875),
    elN=(455,510), haN=(472,590), elF=(285,495), haF=(222,568)), dict(mouth='grin'), None),
 ('20_depan_berdiri.png','front', dict(), dict(mouth='smile'), None),
 ('21_samping_jalan.png','side', dict(head=(400,222),
    knN=(430,730), ftN=(470,874), knF=(310,742), ftF=(266,876),
    elN=(320,498), haN=(288,595), elF=(410,498), haF=(445,595)), dict(mouth='smile'), None),
 ('22_depan_lompat-bintang.png','front', dict(head=(380,198),
    elL=(235,295), haL=(140,178), elR=(525,295), haR=(625,178),
    knL=(270,722), ftL=(240,866), knR=(490,722), ftR=(525,866)), dict(mouth='laugh'), None),
 ('23_depan_pesawat.png','front', dict(elL=(222,392), haL=(138,398), elR=(538,392), haR=(628,398),
    knL=(340,738), ftL=(335,872), knR=(420,738), ftR=(426,872)), dict(mouth='smile'), None),
 ('24_depan_tangan-ke-atas.png','front', dict(head=(380,198),
    elL=(240,262), haL=(182,132), elR=(520,262), haR=(582,132),
    knL=(340,738), ftL=(335,872), knR=(420,738), ftR=(426,872)), dict(mouth='open'), None),
 ('25_depan_jongkok.png','front', dict(hipC=(380,672), shoC=(380,482), head=(380,318),
    shL=(288,492), shR=(472,492), hipL=(330,678), hipR=(430,678),
    knL=(235,725), ftL=(245,885), knR=(525,725), ftR=(515,885),
    elL=(262,575), haL=(330,672), elR=(498,575), haR=(435,678)), dict(mouth='grin'), None),
 ('26_depan_kaget.png','front', dict(elL=(215,428), haL=(275,338), elR=(545,428), haR=(488,338),
    knL=(320,738), ftL=(310,872), knR=(440,738), ftR=(452,872)), dict(mouth='o', brow='raised'), None),
 ('27_samping_baris.png','side', dict(head=(395,216),
    elN=(478,508), haN=(490,612), elF=(260,508), haF=(250,612),
    knN=(392,740), ftN=(396,884), knF=(342,740), ftF=(344,884)), dict(mouth='flat'), None),
 ('28_depan_tendang-samping.png','front', dict(knR=(525,605), ftR=(648,618),
    elL=(252,460), haL=(320,440), elR=(528,438), haR=(475,408)), dict(mouth='grin', brow='angry'), None),
 ('29_samping_mengendap.png','side', dict(hipC=(342,660), shoC=(392,495), head=(448,345),
    knN=(435,708), ftN=(460,880), knF=(296,722), ftF=(256,885),
    shN=(435,512), elN=(502,532), haN=(582,572), elF=(338,568), haF=(408,618)), dict(mouth='smirk', brow='angry'), None),
 ('30_depan_sorak.png','front', dict(head=(380,202),
    elL=(232,308), haL=(145,195), elR=(528,308), haR=(622,195),
    knL=(310,728), ftL=(300,852), knR=(450,728), ftR=(462,852)), dict(mouth='laugh'), None),
]


INK    = (78, 54, 38)
SOFTBROW = (110, 76, 50)
SKIN   = (201, 138, 90);  SKIN_F = (172, 118, 74)
HAIR   = (94, 64, 42);    HAIR_D = (70, 46, 30)
SHIRT  = (245, 185, 33);  SHIRT_F= (211, 154, 22)
PANTS  = (201, 59, 43);   PANTS_F= (168, 47, 34)
SHOE   = (46, 107, 216);  SHOE_F = (35, 88, 178)
WHITE  = (255, 255, 255)
IRIS   = (96, 58, 28)
BLUSH  = (232, 144, 122)
TONGUE = (232, 110, 130)
BALLC  = (201, 59, 43)

def sc(p): return (p[0]*S, p[1]*S)
def scpts(pts): return [sc(p) for p in pts]

def catmull(points, widths=None, closed=False, per=6):
    pts = list(points)
    if closed:
        ext = [pts[-2], pts[-1]] + pts + [pts[0], pts[1]]
        wts = ([widths[-2], widths[-1]] + list(widths) + [widths[0], widths[1]]) if widths else None
        segs = range(2, len(ext)-2)
    else:
        ext = [pts[0]] + pts + [pts[-1]]
        wts = ([widths[0]] + list(widths) + [widths[-1]]) if widths else None
        segs = range(1, len(ext)-2)
    out = []
    for i in segs:
        p0, p1, p2, p3 = ext[i-1], ext[i], ext[i+1], ext[i+2]
        w1 = wts[i] if wts else 0; w2 = wts[i+1] if wts else 0
        for j in range(per):
            t = j/per; t2, t3 = t*t, t*t*t
            x = 0.5*((2*p1[0]) + (-p0[0]+p2[0])*t + (2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2 + (-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3)
            y = 0.5*((2*p1[1]) + (-p0[1]+p2[1])*t + (2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2 + (-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)
            out.append((x, y, w1+(w2-w1)*t))
    if not closed:
        out.append((ext[-2][0], ext[-2][1], wts[-2] if wts else 0))
    return out

def limb_poly(pts, widths, grow=0):
    smp = catmull(pts, widths)
    left, right = [], []
    n = len(smp)
    for i, (x, y, w) in enumerate(smp):
        xa, ya = smp[max(0, i-1)][:2]; xb, yb = smp[min(n-1, i+1)][:2]
        dx, dy = xb-xa, yb-ya; L = math.hypot(dx, dy) or 1
        nx, ny = -dy/L, dx/L; hw = (w+grow)/2
        left.append((x+nx*hw, y+ny*hw)); right.append((x-nx*hw, y-ny*hw))
    return left + right[::-1], smp

def limb(d, pts, widths, color):
    poly, smp = limb_poly(pts, widths, grow=9)
    d.polygon(scpts(poly), fill=INK)
    poly, _ = limb_poly(pts, widths)
    d.polygon(scpts(poly), fill=color)
    for (x, y, w) in [smp[0], smp[-1]]:
        r = w*S/2; cx, cy = sc((x, y))
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color)

def torso(d, pts, widths, color):
    poly, _ = limb_poly(pts, widths, grow=9)
    d.polygon(scpts(poly), fill=INK)
    poly, _ = limb_poly(pts, widths)
    d.polygon(scpts(poly), fill=color)

def poly_smooth(d, pts, color, closed=True, outline=True):
    smp = catmull(pts, closed=closed, per=5)
    d.polygon(scpts([(x, y) for x, y, _ in smp]), fill=color,
              outline=INK if outline else None, width=4*S if outline else 1)

def circ(d, c, r, fill, outline=True):
    c = sc(c); r *= S
    d.ellipse([c[0]-r, c[1]-r, c[0]+r, c[1]+r], fill=fill,
              outline=INK if outline else None, width=4*S if outline else 1)

def hand(d, wrist, elbow, skin, thumb_sign=1):
    dx, dy = wrist[0]-elbow[0], wrist[1]-elbow[1]
    L = math.hypot(dx, dy) or 1; ux, uy = dx/L, dy/L
    vx, vy = -uy*thumb_sign, ux*thumb_sign
    cx, cy = wrist[0]+ux*24, wrist[1]+uy*24
    def pt(a, b): return (cx + ux*a + vx*b, cy + uy*a + vy*b)
    palm = []
    for k in range(16):
        a = k/16*2*math.pi
        palm.append(pt(math.cos(a)*30, math.sin(a)*24))
    d.polygon(scpts(palm), fill=INK)
    # ibu jari
    tc = pt(2, -26)
    d.ellipse([sc((tc[0]-16, tc[1]-13)), sc((tc[0]+16, tc[1]+13))], fill=INK)
    d.ellipse([sc((tc[0]-11, tc[1]-9)), sc((tc[0]+11, tc[1]+9))], fill=skin)
    palm2 = []
    for k in range(16):
        a = k/16*2*math.pi
        palm2.append(pt(math.cos(a)*25, math.sin(a)*20))
    d.polygon(scpts(palm2), fill=skin, outline=INK, width=4*S)
    # garis jari
    for off in (-9, 0, 9):
        a = pt(18, off); b = pt(25, off*0.7)
        d.line([sc(a), sc(b)], fill=INK, width=2*S)

def shoe(d, ft, color, side=False):
    if side:
        rel = [(-36,-30),(20,-34),(44,-12),(52,10),(44,26),(-30,26),(-42,6)]
        cx, cy = ft[0]+6, ft[1]+12
    else:
        rel = [(-40,-24),(40,-24),(48,8),(34,26),(-34,26),(-48,8)]
        cx, cy = ft[0], ft[1]+16
    pts = [(cx+x, cy+y) for x, y in rel]
    poly_smooth(d, pts, color)
    if side:
        d.line([sc((cx-34, cy+20)), sc((cx+42, cy+20))], fill=WHITE, width=4*S)
    else:
        d.line([sc((cx-34, cy+20)), sc((cx+34, cy+20))], fill=WHITE, width=4*S)

def arm_sleeve(d, sh, el, far=False):
    shirt = SHIRT_F if far else SHIRT
    mid = (sh[0]+(el[0]-sh[0])*0.55, sh[1]+(el[1]-sh[1])*0.55)
    limb(d, [sh, mid], [60, 52], shirt)

def arm_fore(d, sh, el, ha, far=False):
    skin = SKIN_F if far else SKIN
    mid = (sh[0]+(el[0]-sh[0])*0.55, sh[1]+(el[1]-sh[1])*0.55)
    limb(d, [mid, el, ha], [46, 42, 34], skin)

def leg(d, hip, kn, ft, far=False, side=False):
    pants = PANTS_F if far else PANTS
    limb(d, [hip, kn], [74, 57], pants)
    limb(d, [kn, ft], [57, 43], pants)
    shoe(d, ft, SHOE_F if far else SHOE, side)

def mouth_draw(d, cx, cy, kind, w=42):
    if kind == 'flat':
        d.line([sc((cx-w, cy)), sc((cx+w, cy))], fill=INK, width=5*S)
    elif kind == 'o':
        r = 15*S; c = sc((cx, cy+4))
        d.ellipse([c[0]-r, c[1]-r, c[0]+r, c[1]+r], fill=(90,40,38), outline=INK, width=4*S)
    elif kind == 'smile':
        d.arc([sc((cx-w, cy-18)), sc((cx+w, cy+28))], 15, 165, fill=INK, width=5*S)
    elif kind == 'smirk':
        d.arc([sc((cx-w-4, cy-16)), sc((cx+w+14, cy+26))], 20, 150, fill=INK, width=5*S)
    elif kind == 'grin':
        d.pieslice([sc((cx-w-2, cy-12)), sc((cx+w+2, cy+32))], 0, 180, fill=(112,54,46), outline=INK, width=3*S)
        d.pieslice([sc((cx-15, cy+14)), sc((cx+15, cy+32))], 0, 180, fill=TONGUE)
    elif kind == 'tongue':
        d.arc([sc((cx-w, cy-16)), sc((cx+w, cy+26))], 15, 165, fill=INK, width=5*S)
        d.rounded_rectangle([sc((cx-15, cy+12)), sc((cx+15, cy+50))], radius=11*S, fill=TONGUE, outline=INK, width=4*S)
    else:
        d.pieslice([sc((cx-w-2, cy-16)), sc((cx+w+2, cy+42))], 0, 180, fill=(90,40,38), outline=INK, width=4*S)
        d.pieslice([sc((cx-18, cy+18)), sc((cx+18, cy+40))], 0, 180, fill=TONGUE)

def eye_draw(d, x, y, kind, w=17, h=23):
    if kind == 'happy':
        d.arc([sc((x-w, y-10)), sc((x+w, y+14))], 180, 360, fill=INK, width=5*S)
    elif kind == 'down':
        d.arc([sc((x-w, y-13)), sc((x+w, y+10))], 0, 180, fill=INK, width=5*S)
    else:
        # mata kawaii: oval cokelat gelap penuh + highlight dobel, tanpa garis kelopak tebal
        d.ellipse([sc((x-w, y-h)), sc((x+w, y+h))], fill=(54,34,20), outline=INK, width=3*S)
        c = sc((x-w//3, y-h//3)); r = 5*S
        d.ellipse([c[0]-r, c[1]-r, c[0]+r, c[1]+r], fill=WHITE)
        c2 = sc((x+w//3, y+h//3)); r2 = 3*S
        d.ellipse([c2[0]-r2, c2[1]-r2, c2[0]+r2, c2[1]+r2], fill=WHITE)
        sgn = -1 if x < 380 else 1
        d.line([sc((x+sgn*w*2//3, y-h+3)), sc((x+sgn*(w+5), y-h-2))], fill=INK, width=3*S)

def brow_front(d, x, y, kind):
    if kind == 'raised':
        d.arc([sc((x-30, y-12)), sc((x+30, y+14))], 200, 340, fill=SOFTBROW, width=5*S)
    elif kind == 'angry':
        inner = -1 if x < 380 else 1
        d.line([sc((x+26*inner, y-8)), sc((x-20*inner, y+8))], fill=SOFTBROW, width=5*S)
    elif kind == 'sad':
        d.line([sc((x-26, y+8)), sc((x+24, y-10))], fill=SOFTBROW, width=5*S)
    else:
        d.arc([sc((x-28, y-8)), sc((x+28, y+12))], 190, 330, fill=SOFTBROW, width=4*S)

def head_pts_front(c):
    cx, cy = c; pts = []
    for k in range(24):
        a = k/24*2*math.pi - math.pi/2
        x = cx + math.cos(a)*HR*1.0
        y = cy + math.sin(a)*HR*0.94
        if math.sin(a) > 0:
            x = cx + (x-cx)*(1 - 0.17*math.sin(a)**2)
        pts.append((x, y))
    return pts

def head_front_boy(d, c, face):
    cx, cy = c
    for sx in (-HR+2, HR-2):
        d.ellipse([sc((cx+sx-17, cy+8)), sc((cx+sx+17, cy+56))], fill=SKIN, outline=INK, width=5*S)
    poly_smooth(d, head_pts_front(c), SKIN)
    if face.get('blush', True):
        for sx in (-84, 84):
            d.ellipse([sc((cx+sx-26, cy+28)), sc((cx+sx+26, cy+54))], fill=BLUSH)
    ek = face.get('eye', 'open')
    eye_draw(d, cx-54, cy+10, ek); eye_draw(d, cx+54, cy+10, ek)
    bk = face.get('brow', 'straight')
    brow_front(d, cx-54, cy-30, bk); brow_front(d, cx+54, cy-30, bk)
    # hidung depan: lekuk kecil
    d.arc([sc((cx-11, cy+30)), sc((cx+13, cy+50))], 20, 170, fill=INK, width=4*S)
    mouth_draw(d, cx, cy+72, face.get('mouth', 'smile'))
    # rambut digambar terakhir: poni menutupi pangkal alis secara natural
    hair_rel = [(-150,18),(-148,-52),(-112,-112),(-48,-146),(30,-152),(104,-128),(144,-64),(150,16),
                (118,-14),(92,-36),(58,-18),(26,-38),(-8,-18),(-42,-38),(-76,-16),(-106,-34),(-132,-12)]
    poly_smooth(d, [(cx+x, cy+y) for x, y in hair_rel], HAIR)
    for fx0, fy0, fx1, fy1 in [(-84,-98,-60,-30),(-16,-112,8,-40),(56,-104,78,-34)]:
        d.arc([sc((cx+fx0, cy+fy0)), sc((cx+fx1, cy+fy1))], 90, 230, fill=HAIR_D, width=4*S)

def head_side_boy(d, c, face):
    cx, cy = c
    # siluet profil: dahi -> hidung -> bibir -> dagu menyatu
    rel = [(0,-148),(62,-132),(105,-88),(118,-34),(122,2),(140,34),(124,56),(130,74),(122,94),
           (108,124),(62,148),(-10,152),(-78,128),(-125,74),(-148,-8),(-132,-92),(-74,-136)]
    pts = [(cx+x, cy+y) for x, y in rel]
    # rambut belakang dulu (di belakang siluet)
    hair_back = [(cx+x, cy+y) for x, y in [(-150,-20),(-128,84),(-92,112),(-78,20),(-92,-70)]]
    poly_smooth(d, hair_back, HAIR)
    poly_smooth(d, pts, SKIN)
    hair_rel = [(92,-104),(30,-150),(-70,-146),(-136,-82),(-148,4),(-136,88),(-98,104),(-104,-2),(-62,-64),(2,-90),(56,-94)]
    poly_smooth(d, [(cx+x, cy+y) for x, y in hair_rel], HAIR)
    for fx0, fy0, fx1, fy1 in [(-96,-96,-70,-30),(-30,-116,0,-48),(40,-108,64,-40)]:
        d.arc([sc((cx+fx0, cy+fy0)), sc((cx+fx1, cy+fy1))], 90, 230, fill=HAIR_D, width=4*S)
    # telinga profil: isian kulit + busur luar saja
    d.ellipse([sc((cx-68, cy+22)), sc((cx-36, cy+58))], fill=SKIN)
    d.arc([sc((cx-70, cy+20)), sc((cx-34, cy+60))], 90, 270, fill=INK, width=4*S)
    d.ellipse([sc((cx+2, cy+36)), sc((cx+52, cy+62))], fill=BLUSH)
    eye_draw(d, cx+42, cy-4, face.get('eye', 'open'), w=17, h=23)
    bk = face.get('brow', 'straight'); x = cx+42
    if bk == 'raised':
        d.arc([sc((x-28, cy-62)), sc((x+28, cy-34))], 200, 340, fill=SOFTBROW, width=5*S)
    elif bk == 'angry':
        d.line([sc((x-28, cy-48)), sc((x+26, cy-34))], fill=SOFTBROW, width=5*S)
    elif bk == 'sad':
        d.line([sc((x-28, cy-34)), sc((x+26, cy-48))], fill=SOFTBROW, width=5*S)
    else:
        d.arc([sc((x-26, cy-52)), sc((x+26, cy-30))], 190, 330, fill=SOFTBROW, width=5*S)
    mouth_draw(d, cx+84, cy+88, face.get('mouth', 'smile'), w=30)

# --- variasi karakter: 1 anak + 4 hewan (body/pose sama, kepala & warna beda) ---
CHARS = {
 'boy':   dict(head='boy', fur=(201,138,90), fur_d=(172,118,74), shirt=SHIRT, shirt_d=SHIRT_F, pants=PANTS, pants_d=PANTS_F, shoe=SHOE, shoe_d=SHOE_F),
 'cat':   dict(head='cat', fur=(246,220,194), fur_d=(224,196,166), shirt=(38,166,154), shirt_d=(31,140,130), pants=(232,164,52), pants_d=(204,142,40), shoe=(232,96,76), shoe_d=(204,78,62)),
 'rabbit':dict(head='rabbit', fur=(247,238,232), fur_d=(232,216,208), shirt=(244,144,178), shirt_d=(222,120,156), pants=(128,120,220), pants_d=(108,100,196), shoe=(214,84,130), shoe_d=(190,70,114)),
 'bear':  dict(head='bear', fur=(146,102,64), fur_d=(124,84,50), shirt=(84,168,84), shirt_d=(68,146,68), pants=(96,66,40), pants_d=(80,54,32), shoe=(196,150,92), shoe_d=(172,128,74)),
 'fox':   dict(head='fox', fur=(240,140,50), fur_d=(218,118,38), shirt=(52,120,224), shirt_d=(42,100,196), pants=(30,120,128), pants_d=(24,100,108), shoe=(238,238,238), shoe_d=(212,212,212)),
}
CUR = CHARS['boy']
SUBSET = ['20_depan_berdiri.png','10_depan_lambaikan-tangan.png','22_depan_lompat-bintang.png',
          '26_depan_kaget.png','30_depan_sorak.png','21_samping_jalan.png','18_samping_lari.png',
          '04_samping_tendang.png','09_samping_terbang.png','06_samping_ketawa.png']
PINK = (244,150,170); CREAM = (250,240,220); DARK = (52,38,34)

def set_char(name):
    global CUR, SKIN, SKIN_F, SHIRT, SHIRT_F, PANTS, PANTS_F, SHOE, SHOE_F
    CUR = CHARS[name]
    SKIN, SKIN_F = CUR['fur'], CUR['fur_d']
    SHIRT, SHIRT_F = CUR['shirt'], CUR['shirt_d']
    PANTS, PANTS_F = CUR['pants'], CUR['pants_d']
    SHOE, SHOE_F = CUR['shoe'], CUR['shoe_d']

def rellipse(cx, cy, rx, ry, ang):
    a = math.radians(ang); pts = []
    for k in range(20):
        t = k/20*2*math.pi
        x, y = math.cos(t)*rx, math.sin(t)*ry
        pts.append((cx + x*math.cos(a) - y*math.sin(a), cy + x*math.sin(a) + y*math.cos(a)))
    return pts

def head_front_animal(d, c, face, an):
    cx, cy = c; fur = CUR['fur']
    if an == 'cat':
        earL = [(cx-124,cy-70),(cx-142,cy-162),(cx-56,cy-112)]; earR = [(cx+x,cy+y) for x,y in [(124,-70),(142,-162),(56,-112)]]
        poly_smooth(d, earL, fur); poly_smooth(d, earR, fur)
        for e in (earL, earR):
            inn = [(x+(cx-x)*0.28, y+(cy-58-y)*0.28) for x, y in e]
            d.polygon(scpts(inn), fill=PINK)
    elif an == 'rabbit':
        for sx, ang in ((-64,-12),(64,10)):
            d.polygon(scpts(rellipse(cx+sx, cy-196, 33, 94, ang)), fill=fur, outline=INK, width=5*S)
            d.polygon(scpts(rellipse(cx+sx, cy-190, 17, 66, ang)), fill=PINK)
    elif an == 'bear':
        for sx in (-106, 106):
            circ(d, (cx+sx, cy-102), 42, fur); circ(d, (cx+sx, cy-102), 20, CREAM, outline=False)
    elif an == 'fox':
        earL = [(cx-122,cy-66),(cx-146,cy-190),(cx-50,cy-112)]; earR = [(cx+x,cy+y) for x,y in [(122,-66),(146,-190),(50,-112)]]
        poly_smooth(d, earL, fur); poly_smooth(d, earR, fur)
        for e in (earL, earR):
            inn = [(x+(cx-x)*0.3, y+(cy-70-y)*0.3) for x, y in e]
            d.polygon(scpts(inn), fill=PINK)
            tip = [e[1], (e[1][0]+(e[0][0]-e[1][0])*0.35, e[1][1]+(e[0][1]-e[1][1])*0.35),
                   (e[1][0]+(e[2][0]-e[1][0])*0.35, e[1][1]+(e[2][1]-e[1][1])*0.35)]
            d.polygon(scpts(tip), fill=DARK)
    poly_smooth(d, head_pts_front(c), fur)
    if an == 'fox':  # pipi/dagu putih
        d.ellipse([sc((cx-78, cy+14)), sc((cx+78, cy+118))], fill=CREAM)
        for sx in (-1, 1):
            poly_smooth(d, [(cx+sx*116,cy+2),(cx+sx*154,cy+30),(cx+sx*114,cy+54)], fur)
    if an == 'bear':  # moncong krem
        d.ellipse([sc((cx-62, cy+16)), sc((cx+62, cy+102))], fill=CREAM, outline=INK, width=5*S)
    if an in ('cat', 'rabbit'):
        for sx in (-84, 84):
            d.ellipse([sc((cx+sx-24, cy+28)), sc((cx+sx+24, cy+52))], fill=BLUSH)
    ek = face.get('eye', 'open')
    eye_draw(d, cx-54, cy+8, ek); eye_draw(d, cx+54, cy+8, ek)
    if an == 'cat':
        for fx in (-34, 0, 34):
            d.line([sc((cx+fx, cy-104)), sc((cx+fx, cy-78))], fill=CUR['fur_d'], width=5*S)
        d.polygon(scpts([(cx-11,cy+36),(cx+11,cy+36),(cx,cy+52)]), fill=PINK, outline=INK, width=3*S)
        for sx in (-1, 1):
            d.arc([sc((cx+sx*2-20, cy+46)), sc((cx+sx*2+20, cy+72))], 10, 170, fill=INK, width=4*S)
            for dy in (-10, 2, 14):
                d.line([sc((cx+sx*66, cy+50+dy)), sc((cx+sx*128, cy+42+dy))], fill=INK, width=3*S)
    elif an == 'rabbit':
        d.ellipse([sc((cx-10, cy+34)), sc((cx+10, cy+48))], fill=PINK, outline=INK, width=3*S)
        d.arc([sc((cx-26, cy+44)), sc((cx+26, cy+72))], 15, 165, fill=INK, width=5*S)
        d.rounded_rectangle([sc((cx-13, cy+62)), sc((cx+13, cy+86))], radius=5*S, fill=WHITE, outline=INK, width=3*S)
        d.line([sc((cx, cy+64)), sc((cx, cy+84))], fill=INK, width=2*S)
    elif an == 'bear':
        d.ellipse([sc((cx-19, cy+26)), sc((cx+19, cy+50))], fill=DARK)
        d.line([sc((cx, cy+50)), sc((cx, cy+68))], fill=INK, width=4*S)
        d.arc([sc((cx-28, cy+52)), sc((cx+28, cy+86))], 15, 165, fill=INK, width=5*S)
    elif an == 'fox':
        d.ellipse([sc((cx-13, cy+34)), sc((cx+13, cy+52))], fill=DARK)
        d.arc([sc((cx-30, cy+48)), sc((cx+30, cy+80))], 15, 165, fill=INK, width=5*S)

PROFILE = {
 'cat':    [(0,-148),(60,-134),(102,-90),(116,-36),(118,4),(130,36),(114,58),(120,76),(110,98),(98,124),(58,148),(-10,152),(-78,128),(-125,74),(-148,-8),(-132,-92),(-74,-136)],
 'rabbit': [(0,-146),(58,-130),(100,-86),(114,-30),(116,8),(124,34),(112,54),(118,74),(114,96),(102,122),(60,146),(-10,150),(-78,126),(-124,72),(-146,-8),(-130,-90),(-72,-134)],
 'bear':   [(0,-148),(64,-130),(106,-84),(120,-28),(128,14),(140,52),(132,92),(114,120),(76,144),(0,152),(-80,124),(-126,70),(-148,-10),(-130,-94),(-74,-136)],
 'fox':    [(0,-148),(62,-132),(104,-86),(116,-28),(124,2),(138,26),(156,52),(134,70),(142,90),(118,118),(76,144),(-6,150),(-80,124),(-126,70),(-148,-8),(-132,-92),(-74,-136)],
}

def head_side_animal(d, c, face, an):
    cx, cy = c; fur = CUR['fur']
    if an == 'cat':
        poly_smooth(d, [(cx-102,cy-96),(cx-110,cy-172),(cx-48,cy-124)], fur)
        poly_smooth(d, [(cx+16,cy-134),(cx+22,cy-202),(cx+74,cy-122)], fur)
        d.polygon(scpts([(cx-88,cy-112),(cx-92,cy-152),(cx-62,cy-122)]), fill=PINK)
        d.polygon(scpts([(cx+30,cy-138),(cx+34,cy-182),(cx+60,cy-132)]), fill=PINK)
    elif an == 'rabbit':
        for ex, ey, ang in ((-36,-196,-14),(40,-190,10)):
            d.polygon(scpts(rellipse(cx+ex, cy+ey, 31, 88, ang)), fill=fur, outline=INK, width=5*S)
            d.polygon(scpts(rellipse(cx+ex, cy+ey+6, 15, 62, ang)), fill=PINK)
    elif an == 'bear':
        circ(d, (cx-84, cy-112), 38, fur); circ(d, (cx-84, cy-112), 18, CREAM, outline=False)
    elif an == 'fox':
        poly_smooth(d, [(cx-66,cy-120),(cx-78,cy-196),(cx-20,cy-128)], fur)
        poly_smooth(d, [(cx+30,cy-132),(cx+44,cy-206),(cx+88,cy-114)], fur)
        d.polygon(scpts([(cx-58,cy-130),(cx-64,cy-172),(cx-34,cy-130)]), fill=PINK)
        d.polygon(scpts([(cx+42,cy-140),(cx+50,cy-182),(cx+72,cy-128)]), fill=PINK)
    poly_smooth(d, [(cx+x, cy+y) for x, y in PROFILE[an]], fur)
    if an == 'fox':
        poly_smooth(d, [(cx+96,cy+48),(cx+150,cy+58),(cx+132,cy+92),(cx+108,cy+104),(cx+88,cy+84),(cx+88,cy+60)], CREAM, outline=False)
    if an == 'bear':
        d.ellipse([sc((cx+72, cy+30)), sc((cx+148, cy+104))], fill=CREAM, outline=INK, width=4*S)
    d.ellipse([sc((cx-68, cy+22)), sc((cx-36, cy+58))], fill=fur)
    d.arc([sc((cx-70, cy+20)), sc((cx-34, cy+60))], 90, 270, fill=INK, width=4*S)
    if an in ('cat', 'rabbit'):
        d.ellipse([sc((cx-14, cy+36)), sc((cx+38, cy+62))], fill=BLUSH)
    eye_draw(d, cx+42, cy-4, face.get('eye', 'open'), w=17, h=23)
    if an == 'cat':
        d.polygon(scpts([(cx+118,cy+28),(cx+136,cy+38),(cx+118,cy+50)]), fill=PINK, outline=INK, width=3*S)
        d.arc([sc((cx+88, cy+56)), sc((cx+124, cy+84))], 10, 160, fill=INK, width=4*S)
        for dy in (-8, 4, 16):
            d.line([sc((cx+108, cy+62+dy)), sc((cx+168, cy+54+dy))], fill=INK, width=3*S)
    elif an == 'rabbit':
        d.ellipse([sc((cx+112, cy+26)), sc((cx+132, cy+42))], fill=PINK, outline=INK, width=3*S)
        d.arc([sc((cx+84, cy+66)), sc((cx+120, cy+92))], 15, 160, fill=INK, width=4*S)
        d.rounded_rectangle([sc((cx+100, cy+84)), sc((cx+124, cy+104))], radius=4*S, fill=WHITE, outline=INK, width=3*S)
    elif an == 'bear':
        d.ellipse([sc((cx+122, cy+38)), sc((cx+150, cy+62))], fill=DARK)
        d.line([sc((cx+130, cy+62)), sc((cx+128, cy+80))], fill=INK, width=4*S)
        d.arc([sc((cx+104, cy+70)), sc((cx+138, cy+98))], 15, 150, fill=INK, width=4*S)
    elif an == 'fox':
        d.ellipse([sc((cx+140, cy+42)), sc((cx+162, cy+62))], fill=DARK)
        d.arc([sc((cx+100, cy+72)), sc((cx+138, cy+102))], 15, 160, fill=INK, width=4*S)

def head_front(d, c, face):
    return head_front_boy(d, c, face) if CUR['head'] == 'boy' else head_front_animal(d, c, face, CUR['head'])

def head_side(d, c, face):
    return head_side_boy(d, c, face) if CUR['head'] == 'boy' else head_side_animal(d, c, face, CUR['head'])

def tail(d, P, view):
    an = CUR['head']
    if an == 'boy':
        return
    hc = P['hipC']; fur = CUR['fur']
    if view == 'side':
        if an == 'cat':
            limb(d, [(hc[0]-52,hc[1]+10),(hc[0]-118,hc[1]+66),(hc[0]-146,hc[1]+150),(hc[0]-122,hc[1]+228)], [30,26,20], fur)
            circ(d, (hc[0]-122,hc[1]+228), 17, CUR['fur_d'], outline=False)
        elif an == 'rabbit':
            circ(d, (hc[0]-64, hc[1]+18), 34, fur)
        elif an == 'bear':
            d.ellipse([sc((hc[0]-98,hc[1]-12)), sc((hc[0]-38,hc[1]+42))], fill=CUR['fur_d'], outline=INK, width=5*S)
        elif an == 'fox':
            poly_smooth(d, [(hc[0]-36,hc[1]-34),(hc[0]-148,hc[1]+24),(hc[0]-176,hc[1]+126),(hc[0]-118,hc[1]+214),(hc[0]-52,hc[1]+128)], fur)
            d.polygon(scpts([(hc[0]-176,hc[1]+126),(hc[0]-118,hc[1]+214),(hc[0]-88,hc[1]+158)]), fill=CREAM)
    else:
        if an == 'cat':
            limb(d, [(hc[0]+64,hc[1]+16),(hc[0]+118,hc[1]+84),(hc[0]+114,hc[1]+168)], [27,23,18], fur)
        elif an == 'rabbit':
            circ(d, (hc[0]+82, hc[1]+26), 30, fur)
        elif an == 'bear':
            circ(d, (hc[0]+78, hc[1]+22), 26, CUR['fur_d'])
        elif an == 'fox':
            poly_smooth(d, [(hc[0]+92,hc[1]-24),(hc[0]+188,hc[1]+56),(hc[0]+178,hc[1]+184),(hc[0]+102,hc[1]+124)], fur)
            d.ellipse([sc((hc[0]+128,hc[1]+128)), sc((hc[0]+184,hc[1]+190))], fill=CREAM)

def render(view, ov, face, prop, char='boy'):
    set_char(char)
    P = dict(FB if view == 'front' else SB); P.update(ov)
    im = Image.new('RGBA', (W*S, H*S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([sc((230, 897)), sc((530, 933))], fill=(0, 0, 0, 70))
    tail(d, P, view)
    if view == 'front':
        leg(d, P['hipL'], P['knL'], P['ftL'], far=True)
        leg(d, P['hipR'], P['knR'], P['ftR'])
        arm_sleeve(d, P['shL'], P['elL'], far=True)
        arm_sleeve(d, P['shR'], P['elR'])
        # panggul celana mengikuti titik pinggul
        hc = P['hipC']
        pelvis = [(hc[0]+x, hc[1]+y) for x, y in [(-92,-30),(92,-30),(80,36),(40,52),(0,40),(-40,52),(-80,36)]]
        poly_smooth(d, pelvis, PANTS, outline=False)
        limb(d, [(P['head'][0], P['head'][1]+118), P['shoC']], [62, 72], SKIN)  # leher
        scx, scy = P['shoC']
        torso_rel = [(-38,-88),(38,-88),(84,-70),(98,-10),(96,80),(84,146),(-84,146),(-96,80),(-98,-10),(-84,-70)]
        poly_smooth(d, [(scx+x, scy+y) for x, y in torso_rel], SHIRT)
        arm_fore(d, P['shL'], P['elL'], P['haL'], far=True)
        arm_fore(d, P['shR'], P['elR'], P['haR'])
        head_front(d, P['head'], face)
        hand(d, P['haL'], P['elL'], SKIN_F, thumb_sign=1)
        hand(d, P['haR'], P['elR'], SKIN, thumb_sign=-1)
    else:
        leg(d, P['hipF'], P['knF'], P['ftF'], far=True, side=True)
        leg(d, P['hipN'], P['knN'], P['ftN'], side=True)
        arm_sleeve(d, P['shF'], P['elF'], far=True)
        arm_sleeve(d, P['shN'], P['elN'])
        arm_fore(d, P['shF'], P['elF'], P['haF'], far=True)
        hc = P['hipC']
        pelvis = [(hc[0]+x, hc[1]+y) for x, y in [(-72,-28),(68,-32),(84,14),(46,52),(-4,58),(-54,40),(-78,0)]]
        poly_smooth(d, pelvis, PANTS_F, outline=False)
        limb(d, [(P['head'][0]-8, P['head'][1]+118), P['shoC']], [60, 68], SKIN)
        scx, scy = P['shoC']
        if abs(scx-hc[0]) > 90:  # badan horizontal (terbang): torso diagonal
            torso(d, [P['shoC'], hc], [168, 158], SHIRT)
        else:
            torso_rel = [(-34,-84),(40,-80),(74,-36),(70,70),(58,152),(-52,152),(-72,60),(-74,-36)]
            poly_smooth(d, [(scx+x, scy+y) for x, y in torso_rel], SHIRT)
        arm_fore(d, P['shN'], P['elN'], P['haN'])
        head_side(d, P['head'], face)
        hand(d, P['haN'], P['elN'], SKIN, thumb_sign=1)
    if prop == 'ball':
        hand_p = P.get('haN') or P.get('haR')
        circ(d, (hand_p[0]-30, hand_p[1]-34), 27, BALLC)
    return im.resize((W, H), Image.LANCZOS)

# Pose hewan UNIK per karakter (tidak meniru pose boy / hewan lain)
ANIMAL_POSES = {
'cat': [
 ('01_depan_stretch.png','front', dict(head=(380,205), shoC=(380,382),
    elL=(300,270), haL=(352,148), elR=(460,270), haR=(412,148),
    knL=(335,735), ftL=(362,882), knR=(425,735), ftR=(402,882)), dict(mouth='open', brow='raised'), None),
 ('02_depan_knead.png','front', dict(elL=(255,475), haL=(330,545), elR=(505,475), haR=(435,575),
    knL=(305,715), ftL=(295,872), knR=(455,715), ftR=(470,872)), dict(mouth='smile', eye='happy'), None),
 ('03_depan_startled-arch.png','front', dict(head=(380,200),
    elL=(200,430), haL=(138,488), elR=(560,430), haR=(628,488),
    knL=(285,730), ftL=(258,872), knR=(475,730), ftR=(508,872)), dict(mouth='o', brow='raised'), None),
 ('04_depan_grooming.png','front', dict(head=(365,222),
    elR=(540,430), haR=(502,302), elL=(270,490), haL=(335,545),
    knL=(300,722), ftL=(398,862), knR=(460,722), ftR=(368,868)), dict(mouth='smirk', eye='happy'), None),
 ('05_depan_pounce-ready.png','front', dict(hipC=(380,650), shoC=(380,470), head=(380,302),
    shL=(292,482), shR=(468,482), hipL=(335,655), hipR=(425,655),
    elL=(245,548), haL=(292,642), elR=(515,548), haR=(478,648),
    knL=(262,732), ftL=(248,878), knR=(498,732), ftR=(518,878)), dict(mouth='open', brow='angry'), None),
 ('01_samping_pounce.png','side', dict(shoC=(410,380), hipC=(330,520), head=(458,252),
    shN=(432,388), shF=(392,392), elN=(522,432), haN=(608,472), elF=(335,458), haF=(262,508),
    hipN=(350,525), hipF=(312,528), knN=(268,642), ftN=(188,722), knF=(242,562), ftF=(138,612)), dict(mouth='grin'), None),
 ('02_samping_arch-hiss.png','side', dict(shoC=(360,430), hipC=(340,600), head=(432,288),
    elN=(472,402), haN=(558,338), elF=(285,522), haF=(248,602),
    knN=(405,740), ftN=(432,878), knF=(318,745), ftF=(292,878)), dict(mouth='open', brow='angry'), None),
 ('03_samping_stretch-bow.png','side', dict(shoC=(440,520), hipC=(320,430), head=(502,602),
    elN=(542,642), haN=(602,792), elF=(452,662), haF=(512,808),
    hipN=(342,438), hipF=(305,442), knN=(302,622), ftN=(285,872), knF=(268,602), ftF=(232,868)), dict(mouth='smile', eye='happy'), None),
 ('04_samping_yawn.png','side', dict(head=(422,262),
    elN=(458,458), haN=(522,338), elF=(300,518), haF=(278,618),
    knN=(392,740), ftN=(416,878), knF=(322,745), ftF=(288,878)), dict(mouth='o', eye='down'), None),
 ('05_samping_alert-stalk.png','side', dict(hipC=(335,630), shoC=(388,472), head=(442,332),
    elN=(452,502), haN=(522,562), elF=(298,518), haF=(238,578),
    hipN=(358,635), knN=(458,692), ftN=(502,872), knF=(315,715), ftF=(228,868)), dict(mouth='flat'), None),
],
'rabbit': [
 ('01_depan_big-hop.png','front', dict(head=(380,190),
    elL=(230,330), haL=(162,238), elR=(530,330), haR=(602,245),
    knL=(330,692), ftL=(366,802), knR=(430,692), ftR=(400,808)), dict(mouth='laugh', eye='happy'), None),
 ('02_depan_nose-wiggle.png','front', dict(head=(380,218),
    elL=(275,475), haL=(352,522), elR=(485,475), haR=(412,528),
    knL=(350,735), ftL=(352,882), knR=(410,735), ftR=(412,882)), dict(mouth='smile', brow='raised'), None),
 ('03_depan_foot-thump.png','front', dict(elR=(562,482), haR=(448,582), elL=(235,472), haL=(302,588),
    knR=(502,662), ftR=(558,762)), dict(mouth='flat'), None),
 ('04_depan_ear-perk.png','front', dict(head=(380,212),
    elR=(548,362), haR=(528,208), elL=(242,498), haL=(228,605),
    knL=(348,738), ftL=(345,875), knR=(412,738), ftR=(418,875)), dict(mouth='smile', brow='raised'), None),
 ('05_depan_munching.png','front', dict(elL=(258,462), haL=(348,508), elR=(502,462), haR=(418,512),
    knL=(315,730), ftL=(302,872), knR=(445,730), ftR=(458,872)), dict(mouth='smile', eye='happy'), None),
 ('01_samping_hop-cycle.png','side', dict(shoC=(370,385), hipC=(355,560), head=(402,208),
    elN=(328,320), haN=(268,232), elF=(452,332), haF=(522,262),
    hipN=(378,568), hipF=(335,570), knN=(442,668), ftN=(408,778), knF=(312,668), ftF=(268,762)), dict(mouth='laugh', eye='happy'), None),
 ('02_samping_digging.png','side', dict(shoC=(425,472), hipC=(335,585), head=(472,322),
    elN=(508,562), haN=(568,678), elF=(402,558), haF=(462,672),
    hipN=(358,592), knN=(272,702), ftN=(182,828), knF=(362,712), ftF=(318,848)), dict(mouth='grin'), None),
 ('03_samping_sniff-up.png','side', dict(head=(412,182),
    elN=(442,472), haN=(432,548), elF=(328,482), haF=(358,558),
    knN=(392,738), ftN=(396,888), knF=(344,738), ftF=(348,888)), dict(mouth='smile'), None),
 ('04_samping_binky.png','side', dict(shoC=(355,378), hipC=(345,555), head=(388,196),
    elN=(300,315), haN=(212,248), elF=(458,328), haF=(542,272),
    hipN=(368,562), knN=(472,652), ftN=(562,722), knF=(262,668), ftF=(162,748)), dict(mouth='laugh', eye='happy'), None),
 ('05_samping_peek.png','side', dict(hipC=(340,642), shoC=(392,492), head=(458,348),
    elN=(448,502), haN=(458,572), elF=(300,532), haF=(232,592),
    hipN=(362,648), knN=(448,708), ftN=(498,868), knF=(310,722), ftF=(298,878)), dict(mouth='flat'), None),
],
'bear': [
 ('01_depan_roar.png','front', dict(head=(380,212),
    elL=(212,338), haL=(148,228), elR=(548,338), haR=(618,228),
    knL=(280,730), ftL=(252,872), knR=(480,730), ftR=(512,872)), dict(mouth='open', brow='angry'), None),
 ('02_depan_honey-belly.png','front', dict(elL=(258,482), haL=(332,562), elR=(502,482), haR=(432,568),
    knL=(298,735), ftL=(282,872), knR=(462,735), ftR=(478,872)), dict(mouth='smile', eye='happy'), None),
 ('03_depan_sleepy-sway.png','front', dict(head=(406,252),
    elL=(228,522), haL=(212,652), elR=(532,522), haR=(552,652),
    knL=(308,735), ftL=(272,872), knR=(452,735), ftR=(492,872)), dict(mouth='flat', eye='down'), None),
 ('04_depan_bear-hug.png','front', dict(elL=(212,452), haL=(178,542), elR=(548,452), haR=(588,542),
    knL=(318,735), ftL=(308,872), knR=(442,735), ftR=(452,872)), dict(mouth='laugh', eye='happy'), None),
 ('05_depan_ear-scratch.png','front', dict(head=(388,238),
    elR=(562,432), haR=(518,278), elL=(240,508), haL=(222,618),
    knL=(314,735), ftL=(298,872), knR=(446,735), ftR=(462,872)), dict(mouth='flat', eye='down'), None),
 ('01_samping_lumber-walk.png','side', dict(shoC=(340,388), hipC=(355,585), head=(376,205),
    elN=(332,512), haN=(298,622), elF=(428,508), haF=(482,602),
    knN=(432,735), ftN=(478,878), knF=(298,742), ftF=(238,878)), dict(mouth='smile'), None),
 ('02_samping_wake-stretch.png','side', dict(head=(402,192),
    elN=(472,285), haN=(558,188), elF=(292,295), haF=(212,202),
    knN=(418,738), ftN=(452,878), knF=(322,742), ftF=(288,878)), dict(mouth='open', eye='down'), None),
 ('03_samping_paw-swipe.png','side', dict(shoC=(388,398), head=(424,222),
    elN=(482,402), haN=(592,388), elF=(358,472), haF=(422,502),
    knN=(438,732), ftN=(472,875), knF=(312,742), ftF=(268,878)), dict(mouth='grin'), None),
 ('04_samping_sit-rest.png','side', dict(hipC=(340,682), shoC=(368,492), head=(398,328),
    shN=(392,500), elN=(458,568), haN=(478,668), elF=(312,572), haF=(332,672),
    hipN=(362,688), hipF=(322,690), knN=(462,722), ftN=(482,878), knF=(282,728), ftF=(258,878)), dict(mouth='smile', eye='down'), None),
 ('05_samping_sniff-air.png','side', dict(head=(388,182),
    elN=(468,432), haN=(538,268), elF=(300,512), haF=(282,618),
    knN=(396,742), ftN=(406,888), knF=(334,745), ftF=(312,888)), dict(mouth='smile'), None),
],
'fox': [
 ('01_depan_sly-rub.png','front', dict(head=(392,222),
    elL=(272,478), haL=(358,532), elR=(488,478), haR=(408,542),
    knL=(318,732), ftL=(402,868), knR=(442,732), ftR=(362,872)), dict(mouth='smirk'), None),
 ('02_depan_tail-wag.png','front', dict(head=(385,202),
    elL=(218,420), haL=(158,348), elR=(542,420), haR=(608,362),
    knR=(508,678), ftR=(592,762)), dict(mouth='laugh', eye='happy'), None),
 ('03_depan_shh.png','front', dict(head=(380,218),
    elR=(502,448), haR=(408,318), elL=(228,482), haL=(272,568),
    knL=(342,738), ftL=(392,882), knR=(418,738), ftR=(372,882)), dict(mouth='smirk'), None),
 ('04_depan_play-bow.png','front', dict(head=(380,332), shoC=(380,432), hipC=(380,602),
    shL=(290,442), shR=(470,442), elL=(242,542), haL=(252,668), elR=(518,542), haR=(512,668),
    knL=(314,742), ftL=(298,878), knR=(446,742), ftR=(462,878)), dict(mouth='smile', eye='happy'), None),
 ('05_depan_leap-catch.png','front', dict(head=(380,192),
    elR=(538,288), haR=(588,162), elL=(218,432), haL=(148,478),
    knL=(298,698), ftL=(332,808), knR=(478,722), ftR=(522,848)), dict(mouth='open'), None),
 ('01_samping_pounce-twist.png','side', dict(shoC=(360,382), hipC=(330,542), head=(412,228),
    elN=(478,422), haN=(578,458), elF=(292,462), haF=(212,522),
    hipN=(352,548), knN=(468,632), ftN=(568,688), knF=(262,668), ftF=(165,745)), dict(mouth='grin'), None),
 ('02_samping_sly-stalk.png','side', dict(hipC=(330,628), shoC=(392,478), head=(452,332),
    elN=(478,502), haN=(578,518), elF=(302,522), haF=(238,582),
    knN=(472,702), ftN=(548,868), knF=(258,722), ftF=(168,858)), dict(mouth='smirk'), None),
 ('03_samping_victory-spin.png','side', dict(shoC=(368,392), head=(398,202),
    elN=(442,302), haN=(508,208), elF=(312,312), haF=(248,222),
    knN=(382,738), ftN=(432,878), knF=(338,742), ftF=(312,878)), dict(mouth='laugh', eye='happy'), None),
 ('04_samping_curl-peek.png','side', dict(hipC=(340,652), shoC=(378,498), head=(424,362),
    elN=(448,548), haN=(432,652), elF=(328,552), haF=(342,658),
    knN=(458,692), ftN=(442,862), knF=(308,702), ftF=(322,868)), dict(mouth='smile', eye='down'), None),
 ('05_samping_dash.png','side', dict(shoC=(422,412), hipC=(330,562), head=(462,258),
    elN=(332,458), haN=(248,482), elF=(362,478), haF=(272,518),
    hipN=(352,568), knN=(252,668), ftN=(148,762), knF=(452,682), ftF=(518,818)), dict(mouth='grin'), None),
],
}
# Side-view poses removed from the portfolio: front view only, all characters
JOBS = [('boy', p) for p in POSES if p[1] == 'front']
for _an, _plist in ANIMAL_POSES.items():
    for _p in _plist:
        if _p[1] == 'front':
            JOBS.append((_an, _p))
for _ch, (_fn, _view, _ov, _face, _prop) in JOBS:
    os.makedirs(os.path.join(OUT, _ch), exist_ok=True)
    render(_view, _ov, _face, _prop, _ch).save(os.path.join(OUT, _ch, _fn))
print('rendered', len(JOBS))

files = [(ch, p[0]) for ch, p in JOBS]
cols, tw, th = 7, 270, 360
rows = (len(files)+cols-1)//cols
sheet = Image.new('RGB', (cols*tw, rows*th), (38, 34, 31))
dr = ImageDraw.Draw(sheet)
for i, (ch, f) in enumerate(files):
    im = Image.open(os.path.join(OUT, ch, f)).convert('RGBA')
    im.thumbnail((tw-16, th-44))
    x = (i % cols)*tw + (tw-im.width)//2
    y = (i // cols)*th + 6 + (th-44-im.height)//2
    sheet.paste(im, (x, y), im)
    dr.text(((i % cols)*tw+10, (i // cols)*th+th-30), f'{ch[:4]} {f[:20]}', fill=(255, 200, 150))
sheet.save(os.path.join(tempfile.gettempdir(), 'rebuilt_contact.png'))
print('contact saved')
