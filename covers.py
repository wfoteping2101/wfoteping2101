# Book covers drawn in code, plus the finished covers of books that have their own. Pure SVG, drawn in code: no generated images.
# cover_svg(seed) returns an <svg class="cover-art cover-custom"> for the seeds below, or None.
import random

_n = [0]
def _uid():
    _n[0] += 1
    return f"c{_n[0]}"

SERIF = "Fraunces, Georgia, 'Times New Roman', serif"
MONO = "'JetBrains Mono', ui-monospace, Menlo, monospace"
SANS = "Inter, system-ui, sans-serif"

def _grain(fid, alpha=".07"):
    return (f'<filter id="{fid}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/>'
            f'<feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 {alpha}"/></feComponentTransfer></filter>')

# ---------------------------------------------------------------------------
# La Richesse Silencieuse: the unfinished house, paid for month after month from abroad.
def richesse():
    u = _uid()
    G, GL, CR, BG = "#C9A45C", "#E6CB8E", "#F1E7D3", "#0C2A20"
    rnd = random.Random(7)
    o = []
    o.append(f'<defs>{_grain("g" + u)}<radialGradient id="r{u}" cx="50%" cy="66%" r="60%"><stop offset="0" stop-color="#14392C"/><stop offset="1" stop-color="{BG}"/></radialGradient>'
             f'<linearGradient id="t{u}" x1="1" y1="0" x2="0" y2="0" gradientUnits="userSpaceOnUse" gradientTransform="scale(600 1)"><stop offset="0" stop-color="{GL}" stop-opacity=".95"/><stop offset=".55" stop-color="{G}" stop-opacity=".55"/><stop offset="1" stop-color="{G}" stop-opacity=".08"/></linearGradient>'
             f'<path id="p1{u}" d="M 330 560 C 352 470, 420 410, 640 388"/><path id="p2{u}" d="M 352 572 C 376 488, 444 432, 640 418"/><path id="p3{u}" d="M 376 584 C 398 508, 466 456, 640 448"/></defs>')
    o.append(f'<rect width="600" height="900" fill="url(#r{u})"/>')
    # a quiet sun behind the house
    o.append(f'<circle cx="300" cy="620" r="150" fill="{G}" fill-opacity=".03"/><circle cx="300" cy="620" r="150" fill="none" stroke="{G}" stroke-opacity=".1" stroke-width="1"/>')
    # transfers flowing in from abroad: amounts written along the line, fading as they reach the house
    amounts = ["200 €", "350 $", "150 000 FCFA", "100 €", "500 $", "75 000 FCFA", "250 €", "300 $", "50 000 FCFA", "400 €"]
    o.append(f'<clipPath id="k{u}"><rect x="23" y="23" width="554" height="854"/></clipPath><g clip-path="url(#k{u})">')
    for k, pid in enumerate(("p1", "p2", "p3")):
        seq = amounts[k * 3:] + amounts[:k * 3]
        line = "  ·  ".join(seq + seq) + "  ·  "
        o.append(f'<text font-family="{MONO}" font-size="{11 - k}" letter-spacing="1" fill="url(#t{u})"><textPath href="#{pid}{u}" startOffset="{2 + k * 3}%">{line}</textPath></text>')
    o.append('</g>')
    # ground
    o.append(f'<path d="M 64 782 H 536" stroke="{G}" stroke-width="1.2"/>')
    for x in range(78, 530, 22):
        o.append(f'<path d="M {x} 790 l -8 10" stroke="{G}" stroke-opacity=".35" stroke-width=".8"/>')
    # cinder blocks: the walls stopped where the money stopped
    def blocks(x0, x1, y_bottom, rows_full, ragged, fill_op=".07"):
        bw, bh = 28, 14
        for r in range(rows_full + ragged):
            y = y_bottom - (r + 1) * bh
            off = 0 if r % 2 == 0 else bw / 2
            x = x0 - off
            while x < x1:
                a, b = max(x, x0), min(x + bw, x1)
                keep = r < rows_full or rnd.random() < (0.75 if r == rows_full else 0.35)
                if keep and b - a > 4:
                    o.append(f'<rect x="{a + .6:.1f}" y="{y + .6:.1f}" width="{b - a - 1.2:.1f}" height="{bh - 1.2}" fill="{CR}" fill-opacity="{fill_op}" stroke="{CR}" stroke-opacity=".32" stroke-width=".7"/>')
                x += bw
    blocks(174, 300, 776, 6, 2)
    blocks(314, 426, 776, 3, 2)
    blocks(314, 426, 606, 2, 1, ".05")
    # concrete frame: slabs and columns
    def rect(x, y, w, h, op=".9", fill=".05"):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{G}" fill-opacity="{fill}" stroke="{G}" stroke-opacity="{op}" stroke-width="1.1"/>')
    rect(140, 776, 320, 8, fill=".2")
    for cx in (160, 300, 426):
        rect(cx, 620, 14, 156)
        rect(cx, 474, 14, 132)
    rect(140, 606, 320, 14, fill=".14")
    rect(160, 466, 154, 10, fill=".1")   # one beam, never continued
    # rebar waiting at the top of every column
    for cx in (160, 300, 426):
        for i, dx in enumerate((2, 6, 9, 12)):
            lean = (i - 1.5) * 2.2 + rnd.uniform(-1, 1)
            top = 474 if cx != 160 and cx != 300 else 466
            o.append(f'<path d="M {cx + dx} {top} q {lean * .4:.1f} -22 {lean:.1f} -{38 + rnd.randint(0, 14)}" fill="none" stroke="{GL}" stroke-opacity=".8" stroke-width=".9"/>')
    # weeds at the foot of the columns: time passing
    for cx in (156, 296, 422, 452):
        for j in range(5):
            h = rnd.randint(7, 16)
            o.append(f'<path d="M {cx + j * 3} 776 q {rnd.uniform(-4, 4):.1f} -{h / 2:.0f} {rnd.uniform(-6, 6):.1f} -{h}" fill="none" stroke="{G}" stroke-opacity=".5" stroke-width=".8"/>')
    # frame, type
    o.append(f'<rect x="22" y="22" width="556" height="856" fill="none" stroke="{G}" stroke-opacity=".45" stroke-width=".8"/>')
    o.append(f'<text x="300" y="84" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="6" fill="{G}">WILLIAM FOTEPING</text>')
    o.append(f'<text x="300" y="190" text-anchor="middle" font-family="{SERIF}" font-size="74" font-weight="400" fill="{CR}">La Richesse</text>')
    o.append(f'<text x="300" y="272" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="82" font-weight="300" fill="{GL}">Silencieuse</text>')
    o.append(f'<path d="M 270 308 H 330" stroke="{G}" stroke-width="1"/>')
    o.append(f'<text x="300" y="342" text-anchor="middle" font-family="{SANS}" font-size="15" letter-spacing=".6" fill="{CR}" fill-opacity=".78">Le guide d’investissement</text>')
    o.append(f'<text x="300" y="364" text-anchor="middle" font-family="{SANS}" font-size="15" letter-spacing=".6" fill="{CR}" fill-opacity=".78">de la diaspora africaine</text>')
    o.append(f'<text x="300" y="846" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{G}" fill-opacity=".7">GUIDE</text>')
    o.append(f'<rect width="600" height="900" filter="url(#g{u})"/>')
    return "".join(o)

# ---------------------------------------------------------------------------
# Le capital entravé: a land registry plan. A few titled parcels in one hand; everyone else lives on land that
# cannot serve as capital, with a stamp that never comes.
def capital():
    u = _uid()
    PA, INK, RED, OCH, MUTE = "#EDE3CF", "#24170F", "#A8432A", "#C69A4B", "#6B5A48"
    rnd = random.Random(11)
    o = []
    X0, Y0, X1, Y1 = 46, 392, 554, 838
    cols, rows = 9, 8
    cw, ch = (X1 - X0) / cols, (Y1 - Y0) / rows
    # shared jittered vertices so the parcels tile like a real plan
    V = [[(X0 + c * cw + (rnd.uniform(-9, 9) if 0 < c < cols else 0), Y0 + r * ch + (rnd.uniform(-8, 8) if 0 < r < rows else 0)) for c in range(cols + 1)] for r in range(rows + 1)]
    titled = {(0, 6), (0, 7), (0, 8), (1, 6), (1, 7), (1, 8), (2, 7), (2, 8), (3, 8), (2, 6)}
    o.append(f'<defs>{_grain("g" + u, ".09")}<clipPath id="m{u}"><rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}"/></clipPath>'
             f'<path id="s{u}" d="M 190 718 m -58 0 a 58 58 0 1 1 116 0 a 58 58 0 1 1 -116 0"/></defs>')
    o.append(f'<rect width="600" height="900" fill="{PA}"/>')
    o.append(f'<g clip-path="url(#m{u})">')
    for r in range(rows):
        for c in range(cols):
            a, b, cc, d = V[r][c], V[r][c + 1], V[r + 1][c + 1], V[r + 1][c]
            pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (a, b, cc, d))
            mx, my = sum(p[0] for p in (a, b, cc, d)) / 4, sum(p[1] for p in (a, b, cc, d)) / 4
            if (r, c) in titled:
                o.append(f'<polygon points="{pts}" fill="{RED}" fill-opacity=".9" stroke="{PA}" stroke-width="1.4"/>')
                o.append(f'<text x="{mx:.1f}" y="{my + 3:.1f}" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{PA}" fill-opacity=".9">TF {rnd.randint(10, 99)}</text>')
            else:
                o.append(f'<polygon points="{pts}" fill="{OCH}" fill-opacity="{rnd.choice(("0", "0", ".05", ".09"))}" stroke="{INK}" stroke-opacity=".5" stroke-width=".8" stroke-dasharray="3 3"/>')
                if rnd.random() < .55:   # a home that exists, on land that cannot be used as capital
                    s = rnd.uniform(7, 10)
                    hx, hy = mx + rnd.uniform(-8, 8), my + rnd.uniform(-5, 7)
                    o.append(f'<path d="M {hx - s:.1f} {hy:.1f} v {s * .9:.1f} h {2 * s:.1f} v -{s * .9:.1f} M {hx - s - 2:.1f} {hy + 1:.1f} L {hx:.1f} {hy - s * .8:.1f} L {hx + s + 2:.1f} {hy + 1:.1f}" fill="none" stroke="{INK}" stroke-opacity=".62" stroke-width=".9" stroke-linejoin="round"/>')
                    if rnd.random() < .5:
                        for k in range(3):
                            o.append(f'<circle cx="{hx + s + 6 + k * 4:.1f}" cy="{hy + s * .9 - 1:.1f}" r="1.1" fill="{INK}" fill-opacity=".45"/>')
    # one bold line around the parcels held by a single owner
    edge = [V[0][6], V[1][6], V[2][6], V[3][6], V[3][7], V[3][8], V[4][8], V[4][9]]
    o.append('<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in edge) + f'" fill="none" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    # the road the plan never finished
    road = "M 30 650 C 160 610, 250 690, 360 640 S 520 560, 580 590"
    o.append(f'<path d="{road}" fill="none" stroke="{PA}" stroke-width="22"/>')
    o.append(f'<path d="{road}" fill="none" stroke="{INK}" stroke-opacity=".55" stroke-width="1" transform="translate(0 -11)"/><path d="{road}" fill="none" stroke="{INK}" stroke-opacity=".55" stroke-width="1" transform="translate(0 11)" stroke-dasharray="40 14"/>')
    o.append('</g>')
    o.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    # north arrow and scale bar
    o.append(f'<g transform="translate(540 362)" fill="none" stroke="{INK}" stroke-width=".9"><path d="M 0 14 L 0 -12 M -5 -4 L 0 -12 L 5 -4"/></g><text x="526" y="372" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{INK}">N</text>')
    o.append(f'<g transform="translate(46 862)"><rect width="40" height="5" fill="{INK}"/><rect x="40" width="40" height="5" fill="{PA}" stroke="{INK}" stroke-width=".8"/><text y="-5" font-family="{MONO}" font-size="8" fill="{INK}">0</text><text x="40" y="-5" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{INK}">50</text><text x="80" y="-5" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{INK}">100 m</text></g>')
    # the stamp that never comes
    o.append(f'<g transform="rotate(-14 190 718)" opacity=".86"><circle cx="190" cy="718" r="74" fill="{PA}" fill-opacity=".55" stroke="{RED}" stroke-width="2.4"/><circle cx="190" cy="718" r="66" fill="none" stroke="{RED}" stroke-width=".9"/><circle cx="190" cy="718" r="40" fill="none" stroke="{RED}" stroke-width=".9"/>'
             f'<text font-family="{MONO}" font-size="10.5" letter-spacing="2.2" fill="{RED}"><textPath href="#s{u}" textLength="352" lengthAdjust="spacing">TITRE FONCIER · DEMANDE EN ATTENTE ·</textPath></text>'
             f'<text x="190" y="714" text-anchor="middle" font-family="{SERIF}" font-size="15" font-weight="600" fill="{RED}">ORD.</text><text x="190" y="732" text-anchor="middle" font-family="{SERIF}" font-size="15" font-weight="600" fill="{RED}">74-1</text></g>')
    # type
    o.append(f'<text x="300" y="84" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="6" fill="{INK}" fill-opacity=".85">WILLIAM FOTEPING</text>')
    o.append(f'<text x="300" y="186" text-anchor="middle" font-family="{SERIF}" font-size="76" font-weight="600" fill="{INK}">Le capital</text>')
    o.append(f'<text x="300" y="268" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="86" font-weight="400" fill="{RED}">entravé</text>')
    o.append(f'<text x="300" y="320" text-anchor="middle" font-family="{SANS}" font-size="15" letter-spacing=".6" fill="{INK}" fill-opacity=".78">Institutions, investissement</text>')
    o.append(f'<text x="300" y="342" text-anchor="middle" font-family="{SANS}" font-size="15" letter-spacing=".6" fill="{INK}" fill-opacity=".78">et prospérité au Cameroun</text>')
    o.append(f'<text x="554" y="868" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{INK}" fill-opacity=".7">ESSAI</text>')
    o.append(f'<rect width="600" height="900" filter="url(#g{u})"/>')
    return "".join(o)

# ---------------------------------------------------------------------------
# Caméra au poing: a phone viewfinder, mid-recording, with the focus box on a third.
def camera():
    u = _uid()
    PA, AM, RED = "#ECE5D8", "#D4AD6A", "#E5484D"
    X0, Y0, X1, Y1 = 42, 42, 558, 858
    o = []
    o.append(f'<defs>{_grain("g" + u, ".09")}'
             f'<linearGradient id="b{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121215"/><stop offset=".6" stop-color="#0B0B0D"/><stop offset="1" stop-color="#08080A"/></linearGradient>'
             f'<radialGradient id="a{u}" cx="444" cy="198" r="360" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{AM}" stop-opacity=".34"/><stop offset=".7" stop-color="{AM}" stop-opacity="0"/></radialGradient>'
             f'<radialGradient id="r{u}" cx="72" cy="828" r="400" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#8B3A2A" stop-opacity=".42"/><stop offset=".72" stop-color="#8B3A2A" stop-opacity="0"/></radialGradient>'
             f'<filter id="f{u}" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="5"/></filter></defs>')
    o.append(f'<rect width="600" height="900" fill="url(#b{u})"/><rect width="600" height="900" fill="url(#a{u})"/><rect width="600" height="900" fill="url(#r{u})"/>')
    # rule of thirds inside the frame
    w, h = X1 - X0, Y1 - Y0
    for k in (1, 2):
        x, y = X0 + w * k / 3, Y0 + h * k / 3
        o.append(f'<path d="M {x:.1f} {Y0} V {Y1} M {X0} {y:.1f} H {X1}" stroke="{PA}" stroke-opacity=".11" stroke-width="1"/>')
    # frame corners
    L, sw = 54, 2.6
    for cx, cy, dx, dy in ((X0, Y0, 1, 1), (X1, Y0, -1, 1), (X0, Y1, 1, -1), (X1, Y1, -1, -1)):
        o.append(f'<path d="M {cx} {cy + dy * L} V {cy} H {cx + dx * L}" fill="none" stroke="{PA}" stroke-opacity=".88" stroke-width="{sw}"/>')
    # HUD: REC, resolution, timecode
    hud = f'font-family="{SANS}" font-size="13.5" letter-spacing="2.4" fill="{PA}" fill-opacity=".82"'
    o.append(f'<circle cx="75" cy="80" r="11" fill="{RED}" fill-opacity=".55" filter="url(#f{u})"/><circle cx="75" cy="80" r="6.6" fill="{RED}"/>')
    o.append(f'<text x="91" y="85" {hud}>REC</text><text x="532" y="85" text-anchor="end" {hud}>4K</text>')
    o.append(f'<text x="532" y="826" text-anchor="end" {hud} style="font-variant-numeric:tabular-nums">00:00:01:12</text>')
    # focus box on the upper-right third
    fx, fy, s, t = X0 + w * 2 / 3, Y0 + h / 3, 39, 19
    for cx, cy, dx, dy in ((fx - s, fy - s, 1, 1), (fx + s, fy - s, -1, 1), (fx - s, fy + s, 1, -1), (fx + s, fy + s, -1, -1)):
        o.append(f'<path d="M {cx:.1f} {cy + dy * t:.1f} V {cy:.1f} H {cx + dx * t:.1f}" fill="none" stroke="{AM}" stroke-width="2"/>')
    o.append(f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="3.3" fill="{AM}"/>')
    # type
    o.append(f'<text x="75" y="436" font-family="{SANS}" font-size="13" letter-spacing="4.4" fill="{AM}">VLOG · CINÉMA · MONTAGE</text>')
    o.append(f'<text x="72" y="540" font-family="{SERIF}" font-size="104" font-weight="500" letter-spacing="-1" fill="{PA}">Caméra</text>')
    o.append(f'<text x="104" y="638" font-family="{SERIF}" font-style="italic" font-size="104" font-weight="400" letter-spacing="-1" fill="{AM}">au poing</text>')
    o.append(f'<text font-family="{SERIF}" font-style="italic" font-size="23" fill="{PA}" fill-opacity=".82"><tspan x="75" y="700">Vloguer et filmer comme un pro,</tspan><tspan x="75" y="731">avec un téléphone et Bobine</tspan></text>')
    o.append(f'<text x="75" y="826" font-family="{SANS}" font-size="12.5" letter-spacing="5.2" fill="{PA}" fill-opacity=".72">ÉDITIONS BOBINE</text>')
    o.append(f'<rect width="600" height="900" filter="url(#g{u})"/>')
    return "".join(o)


# ---------------------------------------------------------------------------
# La Monnaie, la Terre et le Mérite: three gold emblems on deep green, one per book.
def monnaie():
    u = _uid()
    BG, BG2, G, GL, PA, MUTE = "#06241A", "#0B3D2E", "#B8862B", "#F1CF7A", "#F6F1E3", "#CFE3D8"
    o = []
    o.append(f'<defs>{_grain("g" + u)}<linearGradient id="b{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG2}"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
             f'<linearGradient id="au{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{GL}"/><stop offset="1" stop-color="{G}"/></linearGradient>'
             f'<pattern id="q{u}" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="4.5" height="4.5" fill="{GL}" fill-opacity=".9"/><rect x="6" y="1.5" width="3" height="3" fill="{GL}" fill-opacity=".5"/><rect x="1.5" y="6.5" width="3" height="3" fill="{GL}" fill-opacity=".6"/><rect x="6.5" y="6.5" width="3.5" height="3.5" fill="{GL}" fill-opacity=".35"/></pattern>'
             f'<clipPath id="c1{u}"><circle cx="120" cy="486" r="60"/></clipPath><clipPath id="c2{u}"><circle cx="300" cy="486" r="60"/></clipPath><clipPath id="c3{u}"><circle cx="480" cy="486" r="60"/></clipPath></defs>')
    o.append(f'<rect width="600" height="900" fill="url(#b{u})"/>')
    o.append(f'<rect x="26" y="26" width="548" height="848" fill="none" stroke="{GL}" stroke-opacity=".35" stroke-width="1.2"/>')
    o.append(f'<text x="300" y="88" text-anchor="middle" font-family="{SANS}" font-size="9.5" letter-spacing="3.6" fill="{MUTE}">UN MANIFESTE POUR LES DÉCIDEURS CAMEROUNAIS</text>')
    o.append(f'<text x="300" y="175" text-anchor="middle" font-family="{SERIF}" font-size="50" font-weight="600" letter-spacing="-.5" fill="{PA}">La Monnaie,</text>')
    o.append(f'<text x="300" y="232" text-anchor="middle" font-family="{SERIF}" font-size="50" font-weight="600" letter-spacing="-.5" fill="{PA}">la Terre</text>')
    o.append(f'<text x="300" y="289" text-anchor="middle" font-family="{SERIF}" font-size="50" font-weight="600" letter-spacing="-.5" fill="{PA}">et le Mérite</text>')
    o.append(f'<rect x="240" y="310" width="120" height="2.5" fill="url(#au{u})"/>')
    o.append(f'<text x="300" y="344" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="16.5" fill="#E7D9AD">Trois réformes dures pour un Cameroun qui se construit</text>')
    # 1. money: a coin whose right half becomes a QR code
    o.append(f'<circle cx="120" cy="486" r="64" fill="none" stroke="{GL}" stroke-width="3.5"/>')
    o.append(f'<g clip-path="url(#c1{u})"><rect x="60" y="426" width="60" height="120" fill="{GL}" fill-opacity=".12"/><text x="90" y="502" text-anchor="middle" font-family="{SERIF}" font-size="46" font-weight="700" fill="{GL}">F</text><rect x="120" y="426" width="60" height="120" fill="url(#q{u})"/></g>')
    o.append(f'<line x1="120" y1="422" x2="120" y2="550" stroke="{BG}" stroke-width="3.5"/>')
    # 2. land: furrows under a small factory and an export arrow
    o.append(f'<circle cx="300" cy="486" r="64" fill="none" stroke="{GL}" stroke-width="3.5"/>')
    o.append(f'<g clip-path="url(#c2{u})"><rect x="240" y="494" width="120" height="52" fill="{GL}" fill-opacity=".12"/>'
             f'<path d="M240,508 Q270,497 300,508 T360,508" fill="none" stroke="{GL}" stroke-width="3"/><path d="M240,523 Q270,512 300,523 T360,523" fill="none" stroke="{GL}" stroke-width="3"/><path d="M240,538 Q270,527 300,538 T360,538" fill="none" stroke="{GL}" stroke-width="3"/>'
             f'<rect x="259" y="460" width="22" height="34" fill="{GL}"/><rect x="285" y="445" width="22" height="49" fill="{GL}"/><rect x="311" y="471" width="22" height="23" fill="{GL}"/><path d="M263,460 L274,445 L285,460" fill="{GL}"/>'
             f'<path d="M337,478 L359,456 M359,456 L345,456 M359,456 L359,470" fill="none" stroke="{GL}" stroke-width="3.5" stroke-linecap="round"/></g>')
    # 3. merit: a balanced scale over equal figures
    o.append(f'<circle cx="480" cy="486" r="64" fill="none" stroke="{GL}" stroke-width="3.5"/>')
    o.append(f'<g clip-path="url(#c3{u})"><line x1="480" y1="440" x2="480" y2="498" stroke="{GL}" stroke-width="3.5"/><line x1="440" y1="454" x2="520" y2="454" stroke="{GL}" stroke-width="3.5"/>'
             f'<path d="M428,480 L452,480 L440,454 Z" fill="none" stroke="{GL}" stroke-width="3"/><path d="M508,480 L532,480 L520,454 Z" fill="none" stroke="{GL}" stroke-width="3"/><line x1="458" y1="498" x2="502" y2="498" stroke="{GL}" stroke-width="3.5"/>')
    for i in range(5):
        x = 440 + i * 20
        o.append(f'<circle cx="{x}" cy="514" r="5" fill="{GL}"/><rect x="{x - 5}" y="521" width="10" height="18" rx="2.5" fill="{GL}"/>')
    o.append('</g>')
    for x, a, b in ((120, "LA MONNAIE", "le même franc, un autre support"), (300, "LA TERRE", "cultiver, fabriquer, exporter"), (480, "LE MÉRITE", "un pays n'appartient à personne")):
        o.append(f'<text x="{x}" y="582" text-anchor="middle" font-family="{SERIF}" font-size="15.5" fill="{PA}">{a}</text><text x="{x}" y="601" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="10" fill="{MUTE}">{b}</text>')
    o.append(f'<text x="300" y="668" text-anchor="middle" font-family="{SERIF}" font-size="12.5" fill="#E7D9AD">LIVRE I · Le Cameroun sans espèces</text>')
    o.append(f'<text x="300" y="690" text-anchor="middle" font-family="{SERIF}" font-size="12.5" fill="#E7D9AD">LIVRE II · Ce qui fait fonctionner l’Asie</text>')
    o.append(f'<text x="300" y="712" text-anchor="middle" font-family="{SERIF}" font-size="12.5" fill="#E7D9AD">LIVRE III · Un pays n’appartient à personne</text>')
    o.append(f'<path d="M 110 752 H 490" stroke="{GL}" stroke-opacity=".5" stroke-width="1"/>')
    o.append(f'<text font-family="{SERIF}" font-style="italic" font-size="14.5" fill="{PA}" text-anchor="middle"><tspan x="300" y="784">« Le cash ne cause pas la pauvreté ;</tspan><tspan x="300" y="806">il la rend invisible, lente et coûteuse. »</tspan></text>')
    o.append(f'<text x="300" y="856" text-anchor="middle" font-family="{SANS}" font-size="8.5" letter-spacing="3" fill="{MUTE}">AVEC LE DÉMONSTRATEUR INTERACTIF e-XAF</text>')
    o.append(f'<rect width="600" height="900" filter="url(#g{u})"/>')
    return "".join(o)

# ---------------------------------------------------------------------------
# Les Yeux ouverts: an open eye at dawn; the iris is a neural network, and under it
# five greetings are split into tokens the way a language model splits them.
def yeux():
    import math
    u = _uid()
    CX, CY, EW, EH = 300, 395, 230, 118
    GOLD, GOLD2, CREAM, MIST = "#F2C66D", "#C8902E", "#F7F1E3", "#C9CFEA"
    rnd = random.Random(7)
    o = []
    lid = f"M{CX-EW},{CY} Q{CX},{CY-2*EH} {CX+EW},{CY} Q{CX},{CY+2*EH} {CX-EW},{CY} Z"
    o.append(f'<defs>{_grain("g" + u, ".06")}'
             f'<linearGradient id="b{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151A47"/><stop offset=".55" stop-color="#0C1033"/><stop offset="1" stop-color="#070920"/></linearGradient>'
             f'<linearGradient id="au{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD2}"/></linearGradient>'
             f'<radialGradient id="d{u}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{GOLD}" stop-opacity=".30"/><stop offset=".6" stop-color="{GOLD}" stop-opacity=".06"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>'
             f'<radialGradient id="i{u}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#2A2F6B"/><stop offset="1" stop-color="#11143A"/></radialGradient>'
             f'<clipPath id="e{u}"><path d="{lid}"/></clipPath><clipPath id="f{u}"><rect x="25" y="25" width="550" height="850"/></clipPath></defs>')
    o.append(f'<rect width="600" height="900" fill="url(#b{u})"/>')
    for row in range(5):
        for col in range(16):
            x = 22 + col * 37 + (18 if row % 2 else 0)
            y = 742 + row * 26
            if x > 580: continue
            o.append(f'<path d="M{x},{y-6} L{x+7},{y} L{x},{y+6} L{x-7},{y} Z" fill="none" stroke="{MIST}" stroke-opacity=".07" stroke-width="1"/>')
    o.append(f'<circle cx="{CX}" cy="{CY}" r="300" fill="url(#d{u})"/><g clip-path="url(#f{u})">')
    for i in range(48):
        a = math.pi * i / 47
        r1, r2 = 228, 228 + (26 if i % 2 else 48)
        o.append(f'<line x1="{CX + r1*math.cos(a):.1f}" y1="{CY - r1*math.sin(a):.1f}" x2="{CX + r2*math.cos(a):.1f}" y2="{CY - r2*math.sin(a):.1f}" stroke="{GOLD}" stroke-opacity=".22" stroke-width="1"/>')
    o.append('</g>')
    o.append(f'<path d="{lid}" fill="#E9E4F2" fill-opacity=".06"/><g clip-path="url(#e{u})">')
    R = 102
    o.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#i{u})"/>')
    nodes = []
    for rad, n in ((34, 8), (58, 14), (82, 20)):
        off = rnd.random() * math.pi
        nodes.append([(CX + rad * math.cos(off + 2*math.pi*k/n), CY + rad * math.sin(off + 2*math.pi*k/n)) for k in range(n)])
    for r in range(2):
        for (x1, y1) in nodes[r]:
            for (x2, y2) in sorted(nodes[r + 1], key=lambda p: (p[0]-x1)**2 + (p[1]-y1)**2)[:3]:
                o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{GOLD}" stroke-opacity=".55" stroke-width=".9"/>')
    for (x, y) in nodes[2]:
        o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{CX + R*(x-CX)/82:.1f}" y2="{CY + R*(y-CY)/82:.1f}" stroke="{GOLD}" stroke-opacity=".35" stroke-width=".8"/>')
    for ri, ring in enumerate(nodes):
        for (x, y) in ring:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.6 + ri*0.4:.1f}" fill="{GOLD}"/>')
    o.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="url(#au{u})" stroke-width="3"/>'
             f'<circle cx="{CX}" cy="{CY}" r="21" fill="#05061A"/><circle cx="{CX-7}" cy="{CY-8}" r="5.5" fill="{CREAM}" fill-opacity=".9"/></g>')
    o.append(f'<path d="{lid}" fill="none" stroke="url(#au{u})" stroke-width="4.5" stroke-linejoin="round"/>'
             f'<path d="M{CX-EW-14},{CY} Q{CX},{CY-2*EH-34} {CX+EW+14},{CY}" fill="none" stroke="{GOLD}" stroke-opacity=".45" stroke-width="1.6"/>')
    chips = (("Mbo", "te"), ("Jë", "rë", "jëf"), ("Bon", "jour"), ("I", "ni", "ce"), ("A", "kwa", "ba"))
    labels = ("lingala", "wolof", "français", "bambara", "baoulé")
    widths = [sum(12 + 8.2 * len(p) for p in ch) + 3 * (len(ch) - 1) for ch in chips]
    x, y0 = CX - (sum(widths) + 14 * 4) / 2, CY + 148
    for ch, w, lab in zip(chips, widths, labels):
        xx = x
        for p in ch:
            pw = 12 + 8.2 * len(p)
            o.append(f'<rect x="{xx:.1f}" y="{y0-13}" width="{pw:.1f}" height="22" rx="5" fill="{GOLD}" fill-opacity=".10" stroke="{GOLD}" stroke-opacity=".7" stroke-width="1"/>'
                     f'<text x="{xx+pw/2:.1f}" y="{y0+3}" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="500" fill="{CREAM}">{p}</text>')
            xx += pw + 3
        o.append(f'<text x="{x+w/2:.1f}" y="{y0+25}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="9.5" fill="{MIST}" fill-opacity=".8">{lab}</text>')
        x += w + 14
    o.append(f'<rect x="24" y="24" width="552" height="852" fill="none" stroke="{GOLD}" stroke-opacity=".32" stroke-width="1.1"/>')
    o.append(f'<text x="300" y="80" text-anchor="middle" font-family="{SANS}" font-size="9.6" font-weight="500" letter-spacing="3.4" fill="{MIST}">L’INTELLIGENCE ARTIFICIELLE EXPLIQUÉE</text>'
             f'<text x="300" y="97" text-anchor="middle" font-family="{SANS}" font-size="9.6" font-weight="500" letter-spacing="3.4" fill="{MIST}">À CEUX QUI NE CODENT PAS</text>')
    o.append(f'<text x="300" y="648" text-anchor="middle" font-family="{SANS}" font-size="64" font-weight="800" letter-spacing="-1.5" fill="{CREAM}">Les Yeux</text>'
             f'<text x="300" y="712" text-anchor="middle" font-family="{SANS}" font-size="64" font-weight="800" letter-spacing="-1.5" fill="url(#au{u})">ouverts</text>'
             f'<rect x="245" y="732" width="110" height="2.5" fill="url(#au{u})"/>')
    o.append(f'<text x="300" y="762" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="16.5" fill="#E9DDB8">Pourquoi l’Afrique ne peut plus</text>'
             f'<text x="300" y="783" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="16.5" fill="#E9DDB8">détourner le regard</text>')
    o.append(f'<text x="300" y="842" text-anchor="middle" font-family="{SANS}" font-size="8.4" font-weight="500" letter-spacing="2.2" fill="{MIST}">OUVRIR LA MACHINE  ·  LES MACHINES QUI AGISSENT  ·  L’AFRIQUE DEVANT LA MACHINE</text>')
    o.append(f'<rect width="600" height="900" filter="url(#g{u})"/>')
    return "".join(o)

# ---------------------------------------------------------------------------
# Tout est code: a code window on deep green, the flag's three colours, and four verbs printed by Python.
def code():
    u = _uid()
    BG, BG2, G, R, Y, CR, MU = "#0B1A15", "#12291F", "#007A5E", "#CE1126", "#FCD116", "#F4EFE3", "#A9C2B6"
    o = []
    o.append(f'<defs>{_grain("g" + u, ".06")}<linearGradient id="b{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG2}"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
             f'<pattern id="d{u}" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{MU}" fill-opacity=".14"/></pattern></defs>')
    o.append(f'<rect width="600" height="900" fill="url(#b{u})"/><rect width="600" height="900" fill="url(#d{u})"/>')
    # the flag as three bands across the top, the star in the middle band
    o.append(f'<rect x="0" y="0" width="200" height="14" fill="{G}"/><rect x="200" y="0" width="200" height="14" fill="{R}"/><rect x="400" y="0" width="200" height="14" fill="{Y}"/>')
    o.append(f'<text x="300" y="74" text-anchor="middle" font-family="{SANS}" font-size="10" font-weight="600" letter-spacing="3.6" fill="{MU}">APPRENDRE PYTHON, POUR L’AFRIQUE ET SA DIASPORA</text>')
    # the code window
    x0, y0, w, h = 62, 116, 476, 342
    o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="16" fill="#06110D" stroke="{G}" stroke-opacity=".55" stroke-width="1.4"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="38" rx="16" fill="#0F2219"/><rect x="{x0}" y="{y0 + 22}" width="{w}" height="16" fill="#0F2219"/>')
    for i, c in enumerate((G, R, Y)):
        o.append(f'<circle cx="{x0 + 24 + i * 20}" cy="{y0 + 19}" r="6" fill="{c}"/>')
    o.append(f'<text x="{x0 + w - 18}" y="{y0 + 24}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{MU}">atelier.py</text>')
    K, S, B, C, N = "#FF8FA0", "#FCE08A", "#7FE0C3", "#8FA39C", "#E9F2EE"
    lines = [
        [(C, "# le code est une langue, elle est à vous")],
        [(N, "verbes = ["), (S, '"penser"'), (N, ", "), (S, '"rattraper"'), (N, ",")],
        [(N, "          "), (S, '"critiquer"'), (N, ", "), (S, '"visualiser"'), (N, "]")],
        [],
        [(K, "for"), (N, " verbe "), (K, "in"), (N, " verbes:")],
        [(N, "    "), (B, "print"), (N, "(verbe.upper())")],
    ]
    yy = y0 + 72
    for ln in lines:
        x = x0 + 22
        spans = "".join(f'<tspan fill="{c}">{s.replace("&", "&amp;").replace("<", "&lt;")}</tspan>' for c, s in ln)
        o.append(f'<text x="{x}" y="{yy}" font-family="{MONO}" font-size="15" xml:space="preserve">{spans}</text>')
        yy += 26
    o.append(f'<line x1="{x0 + 18}" y1="{yy - 6}" x2="{x0 + w - 18}" y2="{yy - 6}" stroke="{MU}" stroke-opacity=".25" stroke-dasharray="3 5"/>')
    yy += 18
    for i, v in enumerate(("PENSER", "RATTRAPER", "CRITIQUER", "VISUALISER")):
        o.append(f'<text x="{x0 + 22}" y="{yy + i * 24}" font-family="{MONO}" font-size="15" font-weight="600" fill="{("#3CC79A" if i == 0 else "#FF5A6E" if i == 1 else Y if i == 2 else CR)}" fill-opacity="{1 if i else .95}">{v}</text>')
    o.append(f'<rect x="{x0 + 22 + 10 * 9.2}" y="{yy + 3 * 24 - 13}" width="9" height="16" fill="{Y}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>')
    # the title
    o.append(f'<text x="300" y="604" text-anchor="middle" font-family="{SANS}" font-size="68" font-weight="800" letter-spacing="-2" fill="{CR}">Tout est</text>')
    o.append(f'<text x="300" y="684" text-anchor="middle" font-family="{MONO}" font-size="74" font-weight="600" letter-spacing="-1" fill="{Y}">code<tspan fill="{G}">()</tspan></text>')
    o.append(f'<rect x="230" y="708" width="46" height="3" fill="{G}"/><rect x="277" y="708" width="46" height="3" fill="{R}"/><rect x="324" y="708" width="46" height="3" fill="{Y}"/>')
    o.append(f'<text x="300" y="742" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="16.5" fill="#E7E0C8">Apprendre Python pour penser clair,</text>')
    o.append(f'<text x="300" y="764" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="16.5" fill="#E7E0C8">comprendre son époque et tout visualiser</text>')
    o.append(f'<text x="300" y="838" text-anchor="middle" font-family="{SANS}" font-size="8.6" font-weight="600" letter-spacing="2.4" fill="{MU}">CHAQUE EXEMPLE S’EXÉCUTE DANS LE NAVIGATEUR</text>')
    o.append(f'<rect x="24" y="24" width="552" height="852" fill="none" stroke="{Y}" stroke-opacity=".22" stroke-width="1"/>')
    o.append(f'<rect width="600" height="900" filter="url(#g{u})"/>')
    return "".join(o)

# ---------------------------------------------------------------------------
# Inside Your House: the book's own cover (a cutaway of a modern house with every system labeled),
# kept as the SVG drawn for the book in books/covers/, with its ids made unique on the page.
def house():
    import re
    from pathlib import Path
    u = _uid()
    src = (Path(__file__).resolve().parent / "books" / "covers" / "inside-your-house.svg").read_text(encoding="utf-8")
    src = re.sub(r"<title>.*?</title>", "", src, flags=re.S)
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    body = re.sub(r"^.*?<svg[^>]*>", "", src, count=1, flags=re.S).rsplit("</svg>", 1)[0]
    for i in sorted(set(re.findall(r'id="([^"]+)"', body)), key=len, reverse=True):
        body = body.replace(f'id="{i}"', f'id="{u}{i}"').replace(f"url(#{i})", f"url(#{u}{i})")
    return f'<svg x="0" y="0" width="600" height="900" viewBox="{vb}" preserveAspectRatio="xMidYMid slice">{body}</svg>'

# ---------------------------------------------------------------------------
# La Route de la lumière: the real outline of Cameroon stippled with lights, the five submarine
# cables landing at Limbé, Douala and Kribi. Drawn in code (book/cover.py), kept in books/covers/.
def route():
    import re
    from pathlib import Path
    u = _uid()
    src = (Path(__file__).resolve().parent / "books" / "covers" / "la-route-de-la-lumiere.svg").read_text(encoding="utf-8")
    body = re.sub(r"^.*?<svg[^>]*>", "", src, count=1, flags=re.S).rsplit("</svg>", 1)[0]
    for i in sorted(set(re.findall(r'id="([^"]+)"', body)), key=len, reverse=True):
        body = body.replace(f'id="{i}"', f'id="{u}{i}"').replace(f"url(#{i})", f"url(#{u}{i})").replace(f'href="#{i}"', f'href="#{u}{i}"')
    return body

# ---------------------------------------------------------------------------
# GRAAL: the Grail as a ring of light with the seven Keys around it, the Thread (a copper cable)
# climbing to it from a flooded city. Book I in copper on night blue, Book II in gold on oxblood,
# with the ring broken by a signature, the keyholes empty and the Marshal's legions on the Thread.
def _graal(book):
    import math
    u = _uid()
    one = book == 1
    BG1, BG2 = ("#13324A", "#060B12") if one else ("#3A1018", "#0C0507")
    W1, W2 = ("#0D2633", "#04080C") if one else ("#2A0B11", "#070304")
    A, AL, INK = ("#C8743A", "#F0B27A", "#EFE6D6") if one else ("#D9A441", "#F3D28B", "#F4EBDD")
    rnd = random.Random(11 if one else 23)
    o = [f'<defs>{_grain("g" + u, ".09")}<radialGradient id="b{u}" cx="50%" cy="30%" r="75%"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG2}"/></radialGradient>'
         f'<linearGradient id="w{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{W1}"/><stop offset="1" stop-color="{W2}"/></linearGradient>'
         f'<linearGradient id="c{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{AL}"/><stop offset=".5" stop-color="{A}"/><stop offset="1" stop-color="{AL}"/></linearGradient>'
         f'<radialGradient id="h{u}" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{AL}" stop-opacity=".22"/><stop offset="1" stop-color="{AL}" stop-opacity="0"/></radialGradient>'
         f'<clipPath id="k{u}"><rect x="0" y="0" width="600" height="636"/></clipPath></defs>']
    o.append(f'<rect width="600" height="900" fill="url(#b{u})"/>')
    # stars, sparse
    o.append('<g fill="#fff">' + "".join(f'<circle cx="{rnd.randint(30,570)}" cy="{rnd.randint(110,520)}" r="{rnd.choice([.6,.8,1,1.3])}" fill-opacity="{rnd.choice([.25,.4,.6])}"/>' for _ in range(70)) + '</g>')
    cx, cy, R = 300, 300, 118
    o.append(f'<circle cx="{cx}" cy="{cy}" r="210" fill="url(#h{u})"/>')
    # the mind inside the ring: a lattice of radial lines
    o.append(f'<g stroke="{AL}" stroke-opacity=".22" stroke-width=".8">' + "".join(
        f'<line x1="{cx + 34*math.cos(a):.1f}" y1="{cy + 34*math.sin(a):.1f}" x2="{cx + 98*math.cos(a):.1f}" y2="{cy + 98*math.sin(a):.1f}"/>'
        for a in [i * math.pi / 18 for i in range(36)]) + '</g>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="{AL}" stroke-opacity=".5"/><circle cx="{cx}" cy="{cy}" r="6" fill="{AL}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="104" fill="none" stroke="{AL}" stroke-opacity=".35" stroke-dasharray="1 5" stroke-linecap="round" stroke-width="1.6"/>')
    if one:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{AL}" stroke-opacity=".18" stroke-width="16"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="url(#c{u})" stroke-width="3"/>')
    else:
        # the ring is broken at the top, where the signature passes through
        a0, a1 = math.radians(-62), math.radians(242)
        x0, y0, x1, y1 = cx + R*math.cos(a0), cy + R*math.sin(a0), cx + R*math.cos(a1), cy + R*math.sin(a1)
        o.append(f'<path d="M {x0:.1f} {y0:.1f} A {R} {R} 0 1 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{AL}" stroke-opacity=".18" stroke-width="16"/>'
                 f'<path d="M {x0:.1f} {y0:.1f} A {R} {R} 0 1 1 {x1:.1f} {y1:.1f}" fill="none" stroke="url(#c{u})" stroke-width="3" stroke-linecap="round"/>')
    # the seven Keys
    for i in range(7):
        a = -math.pi / 2 + i * 2 * math.pi / 7
        x, y = cx + 152*math.cos(a), cy + 152*math.sin(a)
        if one:
            o.append(f'<g transform="translate({x:.1f} {y:.1f})" fill="{AL}"><circle r="6.5"/><path d="M -3.6 2 L 3.6 2 L 5.2 15 L -5.2 15 Z"/></g>')
        else:
            o.append(f'<g transform="translate({x:.1f} {y:.1f})" fill="none" stroke="{AL}" stroke-width="1.4"><circle r="6.5"/><path d="M -3.6 2 L 3.6 2 L 5.2 15 L -5.2 15 Z"/></g>')
    if not one:
        # the signature that broke the ring: one stroke through the gap at the top
        o.append(f'<path d="M 206 262 C 226 226, 250 246, 262 214 C 272 188, 256 184, 254 204 C 252 226, 290 222, 306 194 C 318 172, 338 178, 350 166 C 364 152, 392 146, 430 122" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M 372 158 C 392 154, 414 146, 440 136" fill="none" stroke="{INK}" stroke-opacity=".55" stroke-width="1.3" stroke-linecap="round"/>')
    # the Thread: a copper cable from the city to the ring, pulses climbing
    o.append(f'<line x1="{cx}" y1="{cy + R}" x2="{cx}" y2="636" stroke="url(#c{u})" stroke-width="3"/>')
    o.append(f'<g fill="{AL}">' + "".join(f'<circle cx="{cx}" cy="{y}" r="{2.8 if k % 2 else 1.8}"/>' for k, y in enumerate(range(436, 630, 24))) + '</g>')
    # the flooded city
    city = []
    x = 18
    while x < 582:
        w = rnd.randint(22, 52); h = rnd.randint(40, 150)
        if abs(x + w/2 - cx) < 40: h = rnd.randint(30, 60)
        city.append((x, w, h)); x += w + rnd.randint(2, 9)
    o.append(f'<g clip-path="url(#k{u})">')
    for x, w, h in city:
        o.append(f'<rect x="{x}" y="{636 - h}" width="{w}" height="{h + 4}" fill="{BG2}" fill-opacity=".92"/>')
        for wy in range(636 - h + 10, 630, 14):
            for wx in range(x + 5, x + w - 6, 9):
                if rnd.random() < .16: o.append(f'<rect x="{wx}" y="{wy}" width="3.5" height="5" fill="{AL}" fill-opacity="{rnd.choice([.45,.7,.9])}"/>')
    o.append('</g>')
    if not one:
        # the Marshal's legions marching on the Thread
        for k in range(16):
            t = k / 15
            x = 86 + t * 196; y = 618 - t * 6
            s = .55 + t * .35
            o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" fill="{INK}" fill-opacity=".85"><rect x="-4" y="-22" width="8" height="12" rx="1.5"/><rect x="-3" y="-30" width="6" height="7" rx="1"/><rect x="-4" y="-10" width="3" height="10"/><rect x="1" y="-10" width="3" height="10"/></g>')
    # water and reflections
    o.append(f'<rect x="0" y="636" width="600" height="264" fill="url(#w{u})"/><line x1="0" y1="636" x2="600" y2="636" stroke="{AL}" stroke-opacity=".35"/>')
    o.append(f'<g stroke="{AL}" stroke-linecap="round">' + "".join(
        f'<line x1="{(x0 := rnd.randint(10, 560))}" y1="{(yy := rnd.randint(646, 700))}" x2="{x0 + rnd.randint(8, 40)}" y2="{yy}" stroke-opacity="{rnd.choice([.12,.2,.3])}" stroke-width="1.2"/>' for _ in range(46)) + '</g>')
    o.append(f'<g stroke="{AL}" stroke-width="2.4" stroke-opacity=".5">' + "".join(f'<line x1="{cx - 3 + rnd.randint(-3,3)}" y1="{y}" x2="{cx + 3 + rnd.randint(-3,3)}" y2="{y}"/>' for y in range(646, 700, 7)) + '</g>')
    # type
    o.append(f'<text x="300" y="66" text-anchor="middle" font-family="{MONO}" font-size="12.5" letter-spacing="6" fill="{INK}" fill-opacity=".8">WILLIAM FOTEPING</text>')
    o.append(f'<text x="300" y="730" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="7" fill="{AL}">{"BOOK I" if one else "BOOK II"}</text>')
    o.append(f'<text x="300" y="812" text-anchor="middle" font-family="{SERIF}" font-weight="500" font-size="96" letter-spacing="14" fill="{INK}">GRAAL</text>')
    o.append(f'<text x="300" y="856" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="27" fill="{AL}">{"The Last Wage" if one else "The Signature"}</text>')
    o.append(f'<rect x="22" y="22" width="556" height="856" fill="none" stroke="{AL}" stroke-opacity=".28"/>')
    o.append(f'<rect width="600" height="900" filter="url(#g{u})"/>')
    return "".join(o)

def graal1(): return _graal(1)
def graal2(): return _graal(2)

# ---------------------------------------------------------------------------
# 1884: indigo ndop cloth of the Grassfields, the year in gold, and the treaty page signed on the
# Wouri, with its red seal, laid over the river.
def saga1884():
    u = _uid()
    IND, IND2, CL, GO, CW = "#16214A", "#0E1530", "#EFE7D3", "#E3A92B", "#9E2B1E"
    rnd = random.Random(1884)
    o = [f'<defs>{_grain("g" + u, ".1")}<linearGradient id="b{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{IND}"/><stop offset="1" stop-color="{IND2}"/></linearGradient>'
         f'<radialGradient id="s{u}" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#C43A28"/><stop offset="1" stop-color="{CW}"/></radialGradient>'
         f'<pattern id="n{u}" width="75" height="75" patternUnits="userSpaceOnUse">'
         f'<g fill="none" stroke="{CL}" stroke-opacity=".2" stroke-width="2">'
         f'<path d="M 0 0 H 75 M 0 75 H 75 M 0 0 V 75 M 75 0 V 75"/>'
         f'<path d="M 37.5 9 L 66 37.5 L 37.5 66 L 9 37.5 Z"/><path d="M 37.5 21 L 54 37.5 L 37.5 54 L 21 37.5 Z" stroke-opacity=".14"/>'
         f'<circle cx="37.5" cy="37.5" r="5" fill="{CL}" fill-opacity=".22" stroke="none"/>'
         f'<path d="M 0 0 L 9 9 M 75 0 L 66 9 M 0 75 L 9 66 M 75 75 L 66 66" stroke-opacity=".16"/></g>'
         f'<g fill="{CL}" fill-opacity=".14"><circle cx="0" cy="37.5" r="2.4"/><circle cx="75" cy="37.5" r="2.4"/><circle cx="37.5" cy="0" r="2.4"/><circle cx="37.5" cy="75" r="2.4"/></g></pattern></defs>']
    o.append(f'<rect width="600" height="900" fill="url(#b{u})"/><rect width="600" height="900" fill="url(#n{u})"/>')
    # a darker field behind the year, so the numerals read cleanly
    o.append(f'<rect x="60" y="140" width="480" height="250" fill="{IND2}" fill-opacity=".82"/><rect x="60" y="140" width="480" height="250" fill="none" stroke="{GO}" stroke-opacity=".45"/>')
    o.append(f'<text x="300" y="118" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="6" fill="{CL}" fill-opacity=".85">SAGA EN CINQ LIVRES</text>')
    o.append(f'<text x="300" y="318" text-anchor="middle" font-family="{SERIF}" font-weight="600" font-size="168" letter-spacing="4" fill="{GO}">1884</text>')
    o.append(f'<text x="300" y="366" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="30" fill="{CL}">Le pays signé</text>')
    # the Wouri: river lines across the lower half
    o.append(f'<g fill="none" stroke="{CL}" stroke-linecap="round">' + "".join(
        f'<path d="M -10 {y} C 120 {y - 14}, 220 {y + 14}, 320 {y} S 520 {y - 12}, 610 {y + 4}" stroke-opacity="{.10 + .04 * (k % 3)}" stroke-width="1.4"/>' for k, y in enumerate(range(452, 860, 22))) + '</g>')
    # the treaty page
    o.append(f'<g transform="rotate(-4 300 640)"><rect x="128" y="476" width="344" height="300" fill="{CL}"/><rect x="128" y="476" width="344" height="300" fill="none" stroke="#C9B98F"/>')
    o.append(f'<g stroke="#3A3326" stroke-opacity=".38" stroke-width="2" stroke-linecap="round">' + "".join(
        f'<line x1="156" y1="{y}" x2="{rnd.randint(360, 444)}" y2="{y}"/>' for y in range(512, 676, 15)) + '</g>')
    o.append(f'<path d="M 162 718 C 186 690, 204 736, 226 706 S 262 690, 270 716 C 280 734, 306 694, 330 708" fill="none" stroke="#1E1A14" stroke-width="2.4" stroke-linecap="round"/>'
             f'<line x1="156" y1="728" x2="340" y2="728" stroke="#3A3326" stroke-opacity=".4"/>')
    o.append(f'<g transform="translate(404 712)"><path d="M -40 -4 C -42 -30, -20 -44, 2 -42 C 30 -40, 44 -20, 40 4 C 38 30, 14 44, -6 42 C -30 40, -38 22, -40 -4 Z" fill="url(#s{u})"/>'
             f'<circle r="25" fill="none" stroke="#5E160D" stroke-opacity=".6" stroke-width="2"/><text y="7" text-anchor="middle" font-family="{SERIF}" font-weight="600" font-size="20" fill="#F1C9B9" fill-opacity=".85">1884</text>'
             f'<path d="M -12 40 L -22 74 L -6 64 L 2 80 L 8 42" fill="{CW}"/></g></g>')
    o.append(f'<text x="300" y="852" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="6" fill="{CL}">WILLIAM FOTEPING</text>')
    o.append(f'<rect x="22" y="22" width="556" height="856" fill="none" stroke="{GO}" stroke-opacity=".35"/>')
    o.append(f'<rect width="600" height="900" filter="url(#g{u})"/>')
    return "".join(o)

# ---------------------------------------------------------------------------
# Thalès: the book's own cover (Options hebdomadaires), kept from the Thalès site with unique ids.
def thales():
    import re
    from pathlib import Path
    u = _uid()
    src = (Path(__file__).resolve().parent / "books" / "covers" / "options-hebdomadaires.svg").read_text(encoding="utf-8")
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    body = re.sub(r"^.*?<svg[^>]*>", "", src, count=1, flags=re.S).rsplit("</svg>", 1)[0]
    for i in sorted(set(re.findall(r'id="([^"]+)"', body)), key=len, reverse=True):
        body = body.replace(f'id="{i}"', f'id="{u}{i}"').replace(f"url(#{i})", f"url(#{u}{i})")
    return f'<svg x="0" y="0" width="600" height="900" viewBox="{vb}" preserveAspectRatio="xMidYMid slice">{body}</svg>'

# Books whose cover is a finished image from their own platform (SiteProof, TerraGuard, Ndamba).
def _image(name):
    return lambda: f'<image href="/assets/covers/{name}.webp" x="0" y="0" width="600" height="900" preserveAspectRatio="xMidYMid slice"/>'

# ---------------------------------------------------------------------------
# Etali's two books: the cover design of the Etali platform (a real photograph under the book's
# two colours, serif title), rebuilt here in vector so the type stays sharp. Photos: Pexels.
def _etali(photo, c1, c2, title, sub):
    u = _uid()
    o = [f'<defs><linearGradient id="b{u}" x1="0" y1="0" x2=".55" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
         f'<linearGradient id="o{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}" stop-opacity=".95"/><stop offset=".38" stop-color="{c1}" stop-opacity=".75"/>'
         f'<stop offset=".62" stop-color="{c1}" stop-opacity="0"/><stop offset="1" stop-color="{c2}" stop-opacity=".9"/></linearGradient>'
         f'<filter id="t{u}" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="1" stdDeviation="4" flood-color="#000" flood-opacity=".35"/></filter></defs>']
    o.append(f'<rect width="600" height="900" fill="url(#b{u})"/>')
    o.append(f'<image href="/assets/covers/{photo}.webp" x="0" y="0" width="600" height="900" preserveAspectRatio="xMidYMid slice"/>')
    o.append(f'<rect width="600" height="900" fill="url(#o{u})"/><rect width="16" height="900" fill="#000" fill-opacity=".25"/>')
    o.append(f'<text x="58" y="96" font-family="{SANS}" font-weight="700" font-size="15" letter-spacing="4.5" fill="#fff" fill-opacity=".88">ETALI</text>')
    o.append(f'<g filter="url(#t{u})">' + "".join(f'<text x="56" y="{186 + i * 70}" font-family="{SERIF}" font-weight="500" font-size="66" letter-spacing="-.5" fill="#fff">{line}</text>' for i, line in enumerate(title)) + '</g>')
    y0 = 186 + len(title) * 70 + 8
    o.append("".join(f'<text x="58" y="{y0 + i * 27}" font-family="{SANS}" font-size="18.5" fill="#fff" fill-opacity=".95">{line}</text>' for i, line in enumerate(sub)))
    o.append(f'<text x="58" y="846" font-family="{SANS}" font-weight="600" font-size="17" letter-spacing=".6" fill="#fff">William Foteping</text>')
    return "".join(o)

def entreprendre():
    return _etali("etali-entreprendre-photo", "#2c3a8c", "#c4532f", ["Entreprendre", "en Afrique,", "pour de vrai"],
                  ["Ce que c’est vraiment, comment Etali peut", "vous aider, et pourquoi il ne faut jamais", "perdre espoir"])

def etali_action():
    return _etali("etali-en-action-photo", "#2d7a52", "#dc9d27", ["Etali", "en action"],
                  ["20 métiers, 20 histoires : des cas concrets", "pas à pas, en photos et en écrans réels"])

# ---------------------------------------------------------------------------
# Lemon Network Solutions: three books in one series, ink and lemon yellow. UniFi from the Ground Up
# draws a network growing from the gateway; the 30-day launch, a month of checked days; the Project
# Book, a floor plan with access-point coverage and a drawing title block.
def _lemon_frame(u, o, kind):
    Y = "#F2C200"
    o.append(f'<text x="52" y="78" font-family="{MONO}" font-weight="600" font-size="12.5" letter-spacing="4.5" fill="{Y}">LEMON NETWORK SOLUTIONS</text>')
    o.append(f'<text x="548" y="78" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="3" fill="#F4F1E8" fill-opacity=".6">{kind}</text>')
    o.append(f'<line x1="52" y1="96" x2="548" y2="96" stroke="{Y}" stroke-opacity=".5"/>')
    o.append(f'<text x="52" y="852" font-family="{SANS}" font-weight="600" font-size="16" letter-spacing="1" fill="#F4F1E8">William Foteping</text>')
    o.append(f'<rect x="22" y="22" width="556" height="856" fill="none" stroke="{Y}" stroke-opacity=".25"/>')
    o.append(f'<rect width="600" height="900" filter="url(#g{u})"/>')

def unifi():
    import math
    u = _uid(); Y, INK, W = "#F2C200", "#15181D", "#F4F1E8"
    o = [f'<defs>{_grain("g" + u, ".07")}<radialGradient id="b{u}" cx="50%" cy="80%" r="80%"><stop offset="0" stop-color="#22272F"/><stop offset="1" stop-color="{INK}"/></radialGradient></defs>',
         f'<rect width="600" height="900" fill="url(#b{u})"/>']
    o.append(f'<text x="52" y="196" font-family="{SANS}" font-weight="700" font-size="104" letter-spacing="-3" fill="{W}">UniFi</text>')
    o.append(f'<text x="54" y="250" font-family="{SERIF}" font-style="italic" font-size="38" fill="{Y}">from the Ground Up</text>')
    gx, gy = 300, 760
    sw = [(170, 640), (430, 640)]
    aps = [(92, 470), (210, 500), (330, 470), (452, 500), (540, 452)]
    o.append(f'<g stroke="{Y}" stroke-width="2" fill="none">' + "".join(f'<line x1="{gx}" y1="{gy}" x2="{x}" y2="{y}"/>' for x, y in sw) +
             "".join(f'<line x1="{sw[0 if x < 300 else 1][0]}" y1="{sw[0][1]}" x2="{x}" y2="{y}"/>' for x, y in aps) + '</g>')
    for x, y in aps:
        o.append(f'<g fill="none" stroke="{W}" stroke-opacity=".55" stroke-width="1.6">' + "".join(
            f'<path d="M {x - r*math.sin(.9):.1f} {y - r*math.cos(.9):.1f} A {r} {r} 0 0 1 {x + r*math.sin(.9):.1f} {y - r*math.cos(.9):.1f}"/>' for r in (24, 38, 52)) + '</g>')
        o.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{W}"/><circle cx="{x}" cy="{y}" r="4" fill="{Y}"/>')
    for x, y in sw:
        o.append(f'<rect x="{x - 46}" y="{y - 14}" width="92" height="28" rx="4" fill="{INK}" stroke="{W}" stroke-width="1.6"/>' +
                 "".join(f'<rect x="{x - 38 + i * 10}" y="{y - 5}" width="6" height="10" fill="{Y}" fill-opacity="{.95 if i % 3 else .4}"/>' for i in range(8)))
    o.append(f'<rect x="{gx - 64}" y="{gy - 20}" width="128" height="40" rx="6" fill="{Y}"/><text x="{gx}" y="{gy + 5}" text-anchor="middle" font-family="{MONO}" font-weight="600" font-size="13" letter-spacing="2" fill="{INK}">GATEWAY</text>')
    o.append(f'<line x1="52" y1="{gy + 20}" x2="548" y2="{gy + 20}" stroke="{W}" stroke-opacity=".25"/>')
    _lemon_frame(u, o, "FIELD MANUAL")
    return "".join(o)

def msp30():
    u = _uid(); Y, INK, W = "#F2C200", "#15181D", "#F4F1E8"
    o = [f'<defs>{_grain("g" + u, ".07")}</defs>', f'<rect width="600" height="900" fill="{INK}"/>']
    o.append(f'<text x="52" y="190" font-family="{SANS}" font-weight="700" font-size="58" letter-spacing="-1.5" fill="{W}">The 30-Day</text>')
    o.append(f'<text x="52" y="254" font-family="{SANS}" font-weight="700" font-size="58" letter-spacing="-1.5" fill="{W}">Managed Services</text>')
    o.append(f'<text x="52" y="318" font-family="{SANS}" font-weight="700" font-size="58" letter-spacing="-1.5" fill="{Y}">Launch</text>')
    x0, y0, c = 52, 384, 70
    for d in range(30):
        x = x0 + (d % 7) * c; y = y0 + (d // 7) * c
        done = d < 23
        o.append(f'<rect x="{x}" y="{y}" width="{c - 8}" height="{c - 8}" rx="6" fill="{Y if done else "none"}" fill-opacity="{1 if d == 22 else .14 if done else 0}" stroke="{Y if done else W}" stroke-opacity="{.9 if done else .3}" stroke-width="1.4"/>')
        o.append(f'<text x="{x + 9}" y="{y + 20}" font-family="{MONO}" font-size="12" fill="{INK if d == 22 else W}" fill-opacity="{1 if done else .5}">{d + 1}</text>')
        if done and d != 22:
            o.append(f'<path d="M {x + 20} {y + 36} l 9 9 l 17 -19" fill="none" stroke="{Y}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<text x="{x0 + 2 * c}" y="{y0 + 4 * c + 44}" font-family="{MONO}" font-size="12.5" letter-spacing="2" fill="{W}" fill-opacity=".7">DAY 23: FIRST CLIENT SIGNED</text>')
    _lemon_frame(u, o, "PLAYBOOK")
    return "".join(o)

def projectbook():
    u = _uid(); Y, W, BP = "#F2C200", "#F4F1E8", "#10223B"
    o = [f'<defs>{_grain("g" + u, ".07")}<pattern id="p{u}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M 24 0 H 0 V 24" fill="none" stroke="{W}" stroke-opacity=".07"/></pattern>'
         f'<radialGradient id="r{u}"><stop offset="0" stop-color="{Y}" stop-opacity=".34"/><stop offset="1" stop-color="{Y}" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="600" height="900" fill="{BP}"/><rect width="600" height="900" fill="url(#p{u})"/>']
    o.append(f'<text x="52" y="196" font-family="{SERIF}" font-weight="500" font-size="76" fill="{W}">The Project</text>')
    o.append(f'<text x="52" y="270" font-family="{SERIF}" font-weight="500" font-size="76" fill="{Y}">Book</text>')
    # floor plan
    o.append(f'<g fill="none" stroke="{W}" stroke-width="3" stroke-opacity=".85"><rect x="62" y="330" width="476" height="330"/>'
             f'<path d="M 250 330 V 470 M 250 520 V 660 M 62 500 H 200 M 250 500 H 400 M 400 330 V 450 M 400 500 V 660"/></g>')
    o.append(f'<g fill="none" stroke="{W}" stroke-opacity=".5" stroke-width="1.4"><path d="M 250 470 A 50 50 0 0 1 300 520" /><path d="M 400 450 A 50 50 0 0 0 450 500"/></g>')
    for x, y in [(156, 414), (325, 414), (470, 400), (156, 582), (325, 590), (470, 586)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="92" fill="url(#r{u})"/>')
    o.append(f'<g fill="none" stroke="{Y}" stroke-width="1.6" stroke-dasharray="6 5"><path d="M 74 648 H 520 V 586 M 156 648 V 582 M 325 648 V 590 M 470 648 V 586 M 520 648 V 400 H 470 M 520 414 H 325 M 156 414 V 640"/></g>')
    for x, y in [(156, 414), (325, 414), (470, 400), (156, 582), (325, 590), (470, 586)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{W}"/><circle cx="{x}" cy="{y}" r="3.5" fill="{Y}"/>')
    # title block
    o.append(f'<g font-family="{MONO}" fill="{W}"><rect x="316" y="700" width="232" height="104" fill="{BP}" stroke="{W}" stroke-opacity=".7"/>'
             f'<line x1="316" y1="736" x2="548" y2="736" stroke="{W}" stroke-opacity=".5"/><line x1="316" y1="770" x2="548" y2="770" stroke="{W}" stroke-opacity=".5"/><line x1="440" y1="736" x2="440" y2="804" stroke="{W}" stroke-opacity=".5"/>'
             f'<text x="328" y="724" font-size="12.5" letter-spacing="2" fill="{Y}">DESIGN DOCUMENT</text>'
             f'<text x="328" y="758" font-size="11" fill-opacity=".75">SHEET 1 OF 10</text><text x="452" y="758" font-size="11" fill-opacity=".75">US LETTER</text>'
             f'<text x="328" y="792" font-size="11" fill-opacity=".75">WIFI, CAMERAS</text><text x="452" y="792" font-size="11" fill-opacity=".75">CABLING</text></g>')
    _lemon_frame(u, o, "STANDARD")
    return "".join(o)

COVERS = {"richesse-silencieuse": richesse, "la-richesse-silencieuse": richesse, "capital-entrave": capital, "le-capital-entrave": capital, "camera-au-poing": camera, "monnaie-terre-merite": monnaie, "la-monnaie-la-terre-et-le-merite": monnaie, "yeux-ouverts": yeux, "les-yeux-ouverts": yeux, "tout-est-code": code, "inside-your-house": house, "la-route-de-la-lumiere": route, "graal-1": graal1, "graal-2": graal2, "saga-1884": saga1884, "options-hebdomadaires": thales, "proof-pays": _image("proof-pays"), "proof-on-every-job": _image("proof-on-every-job"), "siteproof-field-guide": _image("siteproof-field-guide"), "la-terre-et-la-preuve": _image("la-terre-et-la-preuve"), "lionceaux-1": _image("lionceaux-1"), "code-njangi": _image("code-njangi"), "entreprendre-en-afrique": entreprendre, "etali-en-action": etali_action, "unifi-ground-up": unifi, "msp-30-days": msp30, "project-book": projectbook}

def cover_svg(seed):
    fn = COVERS.get(seed)
    if not fn: return None
    return f'<svg class="cover-art cover-custom" viewBox="0 0 600 900" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Couverture">{fn()}</svg>'
