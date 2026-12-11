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


INK    = (42, 29, 22)
SKIN   = (201, 138, 90);  SKIN_F = (172, 118, 74)
HAIR   = (51, 37, 31);    HAIR_D = (34, 24, 19)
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
    poly, smp = limb_poly(pts, widths, grow=13)
    d.polygon(scpts(poly), fill=INK)
    poly, _ = limb_poly(pts, widths)
    d.polygon(scpts(poly), fill=color)
    for (x, y, w) in [smp[0], smp[-1]]:
        r = w*S/2; cx, cy = sc((x, y))
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color)

def torso(d, pts, widths, color):
    poly, _ = limb_poly(pts, widths, grow=13)
    d.polygon(scpts(poly), fill=INK)
    poly, _ = limb_poly(pts, widths)
    d.polygon(scpts(poly), fill=color)

def poly_smooth(d, pts, color, closed=True, outline=True):
    smp = catmull(pts, closed=closed, per=5)
    d.polygon(scpts([(x, y) for x, y, _ in smp]), fill=color,
              outline=INK if outline else None, width=5*S if outline else 1)

def circ(d, c, r, fill, outline=True):
    c = sc(c); r *= S
    d.ellipse([c[0]-r, c[1]-r, c[0]+r, c[1]+r], fill=fill,
              outline=INK if outline else None, width=5*S if outline else 1)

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
        d.line([sc((cx-w, cy)), sc((cx+w, cy))], fill=INK, width=6*S)
    elif kind == 'o':
        r = 15*S; c = sc((cx, cy+4))
        d.ellipse([c[0]-r, c[1]-r, c[0]+r, c[1]+r], fill=(90,40,38), outline=INK, width=4*S)
    elif kind == 'smile':
        d.arc([sc((cx-w, cy-18)), sc((cx+w, cy+28))], 15, 165, fill=INK, width=6*S)
    elif kind == 'smirk':
        d.arc([sc((cx-w-4, cy-16)), sc((cx+w+14, cy+26))], 20, 150, fill=INK, width=6*S)
    elif kind == 'grin':
        d.rounded_rectangle([sc((cx-w-4, cy-14)), sc((cx+w+4, cy+32))], radius=9*S, fill=WHITE, outline=INK, width=4*S)
        d.line([sc((cx, cy-12)), sc((cx, cy+30))], fill=INK, width=3*S)
        d.line([sc((cx-w+8, cy+9)), sc((cx+w-8, cy+9))], fill=INK, width=2*S)
    elif kind == 'tongue':
        d.arc([sc((cx-w, cy-16)), sc((cx+w, cy+26))], 15, 165, fill=INK, width=6*S)
        d.rounded_rectangle([sc((cx-15, cy+12)), sc((cx+15, cy+50))], radius=11*S, fill=TONGUE, outline=INK, width=4*S)
    else:
        d.pieslice([sc((cx-w-2, cy-16)), sc((cx+w+2, cy+42))], 0, 180, fill=(90,40,38), outline=INK, width=4*S)
        d.pieslice([sc((cx-18, cy+18)), sc((cx+18, cy+40))], 0, 180, fill=TONGUE)

def eye_draw(d, x, y, kind, w=20, h=27):
    if kind == 'happy':
        d.arc([sc((x-w, y-12)), sc((x+w, y+18))], 180, 360, fill=INK, width=7*S)
    elif kind == 'down':
        d.arc([sc((x-w, y-16)), sc((x+w, y+12))], 0, 180, fill=INK, width=6*S)
    else:
        d.ellipse([sc((x-w, y-h)), sc((x+w, y+h))], fill=WHITE, outline=INK, width=4*S)
        r = 10*S; c = sc((x, y+4))
        d.ellipse([c[0]-r, c[1]-r, c[0]+r, c[1]+r], fill=IRIS)
        rp = 5*S
        d.ellipse([c[0]-rp, c[1]-rp, c[0]+rp, c[1]+rp], fill=(20,12,8))
        r2 = 3*S; c2 = sc((x+4, y-3))
        d.ellipse([c2[0]-r2, c2[1]-r2, c2[0]+r2, c2[1]+r2], fill=WHITE)
        d.arc([sc((x-w-2, y-h-4)), sc((x+w+2, y+2))], 180, 340, fill=INK, width=5*S)

def brow_front(d, x, y, kind):
    if kind == 'raised':
        d.arc([sc((x-30, y-12)), sc((x+30, y+14))], 200, 340, fill=INK, width=7*S)
    elif kind == 'angry':
        inner = -1 if x < 380 else 1
        d.line([sc((x+26*inner, y-8)), sc((x-20*inner, y+8))], fill=INK, width=7*S)
    elif kind == 'sad':
        d.line([sc((x-26, y+8)), sc((x+24, y-10))], fill=INK, width=7*S)
    else:
        d.arc([sc((x-28, y-8)), sc((x+28, y+12))], 190, 330, fill=INK, width=7*S)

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

def head_front(d, c, face):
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

def head_side(d, c, face):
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
    eye_draw(d, cx+42, cy-4, face.get('eye', 'open'), w=19, h=26)
    bk = face.get('brow', 'straight'); x = cx+42
    if bk == 'raised':
        d.arc([sc((x-28, cy-62)), sc((x+28, cy-34))], 200, 340, fill=INK, width=7*S)
    elif bk == 'angry':
        d.line([sc((x-28, cy-48)), sc((x+26, cy-34))], fill=INK, width=7*S)
    elif bk == 'sad':
        d.line([sc((x-28, cy-34)), sc((x+26, cy-48))], fill=INK, width=7*S)
    else:
        d.arc([sc((x-26, cy-52)), sc((x+26, cy-30))], 190, 330, fill=INK, width=7*S)
    mouth_draw(d, cx+84, cy+88, face.get('mouth', 'smile'), w=30)

def render(view, ov, face, prop):
    P = dict(FB if view == 'front' else SB); P.update(ov)
    im = Image.new('RGBA', (W*S, H*S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([sc((230, 897)), sc((530, 933))], fill=(0, 0, 0, 70))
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

for fn, view, ov, face, prop in POSES:
    render(view, ov, face, prop).save(os.path.join(OUT, fn))
print('rendered', len(POSES))

files = [p[0] for p in POSES]
cols, tw, th = 6, 300, 400
rows = (len(files)+cols-1)//cols
sheet = Image.new('RGB', (cols*tw, rows*th), (38, 34, 31))
dr = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(os.path.join(OUT, f)).convert('RGBA')
    im.thumbnail((tw-16, th-44))
    x = (i % cols)*tw + (tw-im.width)//2
    y = (i // cols)*th + 6 + (th-44-im.height)//2
    sheet.paste(im, (x, y), im)
    dr.text(((i % cols)*tw+10, (i // cols)*th+th-30), f[:28], fill=(255, 200, 150))
sheet.save(os.path.join(tempfile.gettempdir(), 'rebuilt_contact.png'))
print('contact saved')
