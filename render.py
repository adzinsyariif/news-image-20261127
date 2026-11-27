#!/usr/bin/env python3
"""Render the 27 Nov 2026 broadsheet entry image (1024x1024 PNG). v2: dynamic layout."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "/tmp/news27-build/entry.png"

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_SB = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), (250, 247, 240))
d = ImageDraw.Draw(img)
INK = (24, 22, 20)
GREY = (105, 100, 94)
RULE = (60, 56, 50)

def wrap_px(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---------- Masthead ----------
d.text((W // 2, 8), "THE WORLD TODAY", font=F(SERIF_BLACK, 52), fill=INK, anchor="ma")
d.text((W // 2, 66), "FRIDAY  ·  27 NOVEMBER 2026", font=F(SANS_B, 33), fill=(150, 25, 25), anchor="ma")
d.text((W // 2, 104), "One day's world news in one page — 48 stories, 8 regions, first reported 27 Nov 2026",
       font=F(SANS, 13), fill=GREY, anchor="ma")
d.line([(18, 126), (W - 18, 126)], fill=RULE, width=3)
d.line([(18, 131), (W - 18, 131)], fill=RULE, width=1)

# ---------- Lead banner ----------
d.rectangle([(18, 138), (W - 18, 196)], fill=(150, 25, 25))
d.text((30, 144), "LEAD  ·  Drone strike kills two Italians at Kuwait facility — Iran denies responsibility",
       font=F(SANS_B, 17), fill=(255, 255, 255))
d.text((30, 168), "ALSO  ·  Thanksgiving storm: Macy's 100th parade postponed for first time; 500k+ without power",
       font=F(SANS_B, 15), fill=(255, 225, 200))

# ---------- Timeline strip ----------
d.text((18, 204), "THE DAY SO FAR (UTC)", font=F(SANS_B, 12), fill=INK)
moments = [
    ("00:26", "Chess G3 draw\nreported"),
    ("01:29", "Kuwait strike\ntops feeds"),
    ("05:09 IST", "2 Italians killed\n#1 story"),
    ("08:46", "Prabowo fast-tracks\n$15bn China deals"),
    ("PM", "NZ final election\ncount due"),
    ("13:00 ET", "US markets early\nclose: Black Fri"),
]
x = 18
for t, label in moments:
    d.ellipse([(x + 4, 224), (x + 12, 232)], fill=(150, 25, 25))
    d.text((x, 236), t, font=F(SANS_B, 11), fill=INK)
    for i, ln in enumerate(label.split("\n")):
        d.text((x, 250 + i * 12), ln, font=F(SANS, 10.5), fill=GREY)
    x += 166
d.line([(18, 218), (W - 18, 218)], fill=(200, 195, 185), width=1)
d.line([(18, 282), (W - 18, 282)], fill=RULE, width=2)

# ---------- Region panels (dynamic heights) ----------
PANELS = [
    ("NORTH AMERICA", (30, 80, 160), [
        ("Thanksgiving storm floods US; 500k+ lose power, flights axed", "BBC"),
        ("Macy's 100th Thanksgiving Parade postponed — a first", "AP"),
        ("Black Friday: necessities join gift carts as costs bite", "AP"),
        ("ICE arrests Boston man days after $1M scratch-off win", "AP"),
        ("Judge blocks FCC early licence review of ABC stations", "AP"),
        ("US proposes new tariffs on 14 trading partners", "USTR"),
    ]),
    ("LATIN AMERICA", (170, 60, 120), [
        ("Cartagena: armed men seize supermarket, 30+ hostages", "WH News"),
        ("Flávio Bolsonaro leaves Brazil after election loss", "WH News"),
        ("Mexico president blasts DEA over fentanyl tip lines", "WHIO"),
        ("Brazil–Argentina rift: envoy recalled, Milei uninvited", "Ground News"),
        ("Ecuador gains edge as US shrimp tariffs hit rivals", "AquaAsia"),
        ("Santos port systems restored after ransomware hit", "Dark Reading"),
    ]),
    ("EUROPE", (100, 60, 160), [
        ("Zelensky: US 'too focused on Middle East', soft on Russia", "BBC"),
        ("Depardieu ordered to stand trial over 2018 rape claim", "BBC"),
        ("Norway top court voids climate-disputed oil licences", "C54"),
        ("UK net migration lowest since 1997, pandemic aside", "NYT"),
        ("Diesel tanker capsizes off Ibiza; 1 dead, spill watch", "BBC"),
        ("EU split over budget, $49bn Ukraine loan; ECB pick due", "AP"),
    ]),
    ("MIDDLE EAST", (180, 40, 30), [
        ("Drone strike kills 2 Italians in Kuwait; Iran denies role", "NYT/BBC"),
        ("Israeli strikes kill 10 in Gaza; Hamas weighs response", "AP"),
        ("Houthi hit on Saudi Jazan refinery kills 1, halts units", "NMH"),
        ("Israel strikes Hezbollah rockets in eastern Lebanon", "NMH"),
        ("Cairo fuel-truck fire kills 31, 15 hurt; driver detained", "BBC/AP"),
        ("Kfar Aza remembers Oct 7 fallen at memorial", "C54"),
    ]),
    ("AFRICA", (200, 110, 20), [
        ("Kenya discharges last Ebola patient; DRC toll tops 5,300", "C54"),
        ("DRC's Tshisekedi enacts constitutional reform law", "C54"),
        ("Guinea-Bissau junta pushes elections to 2028", "AP"),
        ("Al-Shabaab claims hundreds dead in Somali ambush", "C54"),
        ("Ghana unveils Heritage banknotes: Nkrumah, Annan", "C54"),
        ("Cheaper HIV prevention jab reaches Africa", "BBC"),
    ]),
    ("ASIA", (20, 140, 130), [
        ("US proposes 15–35% tariffs on 14 partners, 12 in Asia", "USTR"),
        ("China warns retaliation if US curbs AI chip access", "TBR"),
        ("Kim urges wider tactical-nuke missions: state media", "WH News"),
        ("Myanmar rejects parts of ICJ genocide ruling", "BBC"),
        ("Prabowo fast-tracks $15bn China deals: nickel, EV cells", "Mysteel"),
        ("India top court rules on PMLA benches, quashes MP release", "TOI"),
    ]),
    ("OCEANIA", (40, 140, 60), [
        ("NZ final election count due today: 400k special votes", "Newstalk ZB"),
        ("Interim: coalition 67 of 131 — slim majority at stake", "Newstalk ZB"),
        ("Australia widens sandpapergate probe to 2017–18 Ashes", "BBC"),
        ("Kibori tied 2nd at Australian PGA, Sydney", "Newstalk ZB"),
        ("Fiji backs FJ$400m Energy Fiji guarantee in grid plan", "TBR"),
        ("Black Friday warning: half of 'deals' no cheaper — Cons. NZ", "Newstalk ZB"),
    ]),
    ("SPORT & CULTURE", (60, 60, 60), [
        ("Chess worlds: Gukesh–Sindarov marathon draw, level after 3", "Chess.com"),
        ("Lille hand Bayern Munich first defeat of the season", "Bavarian FW"),
        ("Pant scores 128 as 'Stan Stan' in NZ club match", "BBC"),
        ("Geordie Barrett to captain All Blacks for first time", "Newstalk ZB"),
        ("Rodgers hints at final snap; Calvert-Lewin signs to 2029", "BBC"),
        ("'Avengers: Doomsday' to honour Patrick Stewart", "WHIO"),
    ]),
]

COLW = (W - 36 - 10) // 2
HFONT = F(SANS_SB, 11.5)
TEXTW = COLW - 110  # leave room for source tag
LINEH = 13
HDRH = 20

def panel_height(stories):
    h = HDRH + 5
    for head, _ in stories:
        h += LINEH * len(wrap_px(head, HFONT, TEXTW)) + 2
    return h + 4

y = 292
for r in range(4):
    left, right = PANELS[2 * r], PANELS[2 * r + 1]
    rowh = max(panel_height(left[2]), panel_height(right[2]))
    for c, (name, color, stories) in enumerate([left, right]):
        cx = 18 + c * (COLW + 10)
        d.rectangle([(cx, y), (cx + COLW, y + HDRH)], fill=color)
        d.text((cx + 8, y + 3), name, font=F(SANS_B, 13), fill=(255, 255, 255))
        sy = y + HDRH + 5
        for head, src in stories:
            lines = wrap_px(head, HFONT, TEXTW)
            d.text((cx + 4, sy), "•", font=F(SANS_B, 11), fill=color)
            for li, ln in enumerate(lines):
                d.text((cx + 16, sy + li * LINEH), ln, font=HFONT, fill=INK)
            d.text((cx + COLW - 6, sy), src, font=F(SANS, 9), fill=GREY, anchor="ra")
            sy += LINEH * len(lines) + 2
    y += rowh + 6

# ---------- Markets strip ----------
MY = y + 4
d.line([(18, MY), (W - 18, MY)], fill=RULE, width=2)
d.text((18, MY + 6), "MARKETS — into Black Friday (Wed closes; US early close Fri 13:00 ET)", font=F(SANS_B, 13), fill=INK)
mkts = [
    ("S&P 500", "7,228.8", +0.6),
    ("Dow", "50,458.9", +0.9),
    ("Nasdaq 100", "26,210", +0.77),
    ("Gold $/oz", "3,567", -0.64),
    ("WTI $", "84.50", +1.0),
    ("Brent $", "94.61", +3.5),
    ("Bitcoin $", "60,398", +0.7),
    ("Silver $", "41.98", +4.8),
]
x = 18
for name, val, chg in mkts:
    col = (20, 130, 60) if chg >= 0 else (180, 40, 30)
    d.text((x, MY + 28), name, font=F(SANS, 10), fill=GREY)
    d.text((x, MY + 41), val, font=F(SANS_B, 14), fill=INK)
    d.text((x, MY + 59), f"{chg:+.2f}%", font=F(SANS_B, 11), fill=col)
    bh = min(26, abs(chg) * 6)
    by = MY + 90
    if chg >= 0:
        d.rectangle([(x + 6, by - bh), (x + 22, by)], fill=col)
    else:
        d.rectangle([(x + 6, by), (x + 22, by + bh)], fill=col)
    x += 123
d.line([(18, MY + 90), (W - 18, MY + 90)], fill=(190, 185, 175), width=1)

# ---------- Footer + locator ----------
FY = MY + 124
d.text((18, FY), "FRIDAY 27 NOVEMBER 2026  ·  Every story first reported 27 Nov 2026 (any time zone)  ·  Sources tagged per story  ·  No speculation shown as fact",
       font=F(SANS_B, 11), fill=INK)
d.text((18, FY + 16), "Compiled from BBC, AP, NYT, USTR, Mysteel, Newstalk ZB, Chess.com and regional feeds listed in NOTES.md. Market figures: last closes into Black Friday.",
       font=F(SANS, 10), fill=GREY)

MAP = [
    "  ####    ##        #####  ##  ####        ",
    " ########  ##      ############ ######  ##  ",
    "  ######        #################    ####   ",
    "   ####          ###############      ##    ",
    "    ##            ############       ####   ",
    "    #              ##########       ######  ",
    "   ##               ########        ######  ",
    "  ###                ######          ####   ",
    "  ##                  ####            ##    ",
]
mx, my = W - 18 - 44 * 4, FY - 8
for r, row in enumerate(MAP):
    for c, ch in enumerate(row):
        if ch == "#":
            d.ellipse([(mx + c * 4, my + r * 4), (mx + c * 4 + 3, my + r * 4 + 3)], fill=(150, 25, 25))
d.text((mx, my + 38), "LOCATOR", font=F(SANS_B, 8), fill=GREY)

# closing broadsheet rule
d.line([(18, H - 26), (W - 18, H - 26)], fill=RULE, width=1)
d.line([(18, H - 21), (W - 18, H - 21)], fill=RULE, width=3)
d.text((W // 2, H - 18), "—  end of page  ·  Friday 27 November 2026  —", font=F(SANS, 10), fill=GREY, anchor="ma")

img.save(OUT, optimize=True)
print("saved", OUT, "marketsY", MY, "footerY", FY)
