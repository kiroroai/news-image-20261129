#!/usr/bin/env python3
"""Draw The Daily Ledger, a 1024x1024 broadsheet of Sunday 29 November 2026.

Design read: a newspaper front page for a general reader, editorial style.
Dials: ENERGY 2 / RHYTHM 2 / MOTION 1 (a still image).
Palette, one accent only: paper #f8f4ea, ink #191713, deep red #8c1d18 used
for the date, the lead kicker, field tags and the timeline edge. No gradients,
no glow, no pill badges, no emoji, no em dashes anywhere in the text.
Serif masthead and lead headlines (a newspaper's voice); sans for the briefs
(a newspaper's legibility). Every story below was checked against wire
reports published on 29 November 2026; numbers are attributed in the text.
"""

import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 234)
INK = (25, 23, 19)
RED = (140, 29, 24)
GREY = (94, 88, 80)
LIGHT_RULE = (190, 182, 168)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width, keeping words whole."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_scene_ballot(d, x, y, w, h):
    """A ballot box with a ballot sliding into its slot. Scene for the vote."""
    bx, by = x + w // 2 - 34, y + 26
    d.polygon([(bx + 30, by - 32), (bx + 58, by - 26), (bx + 54, by + 2),
               (bx + 36, by - 4)], fill=(255, 255, 255), outline=INK)
    d.line([(bx + 40, by - 20), (bx + 46, by - 12)], fill=RED, width=3)
    d.line([(bx + 46, by - 12), (bx + 54, by - 24)], fill=RED, width=3)
    d.rectangle([bx, by, bx + 68, by + 34], fill=INK)
    d.rectangle([bx + 8, by - 12, bx + 60, by], fill=INK)
    d.rectangle([bx + 26, by - 10, bx + 42, by - 2], fill=PAPER)


def draw_scene_racecar(d, x, y, w, h):
    """A flat race car silhouette. Scene for the Qatar Grand Prix."""
    cx = x + w // 2
    d.rectangle([cx - 62, y + 18, cx - 46, y + 40], fill=INK)  # rear wing
    d.polygon([(cx - 52, y + 40), (cx + 58, y + 40), (cx + 66, y + 52),
               (cx - 58, y + 52)], fill=RED)  # body
    d.polygon([(cx - 6, y + 26), (cx + 22, y + 26), (cx + 34, y + 40),
               (cx - 10, y + 40)], fill=INK)  # cockpit
    d.ellipse([cx - 52, y + 48, cx - 28, y + 66], fill=INK)  # rear wheel
    d.ellipse([cx + 30, y + 48, cx + 54, y + 66], fill=INK)  # front wheel
    d.ellipse([cx - 46, y + 54, cx - 34, y + 62], fill=PAPER)
    d.ellipse([cx + 36, y + 54, cx + 48, y + 62], fill=PAPER)


def draw_scene_quake(d, x, y, w, h):
    """A seismograph trace over a ground line. Scene for the quake."""
    d.line([(x + 8, y + 52), (x + w - 8, y + 52)], fill=INK, width=3)
    pts = [(x + 10, y + 30), (x + 30, y + 30), (x + 40, y + 12),
           (x + 50, y + 48), (x + 60, y + 20), (x + 70, y + 42),
           (x + 82, y + 8), (x + 94, y + 50), (x + 106, y + 26),
           (x + 118, y + 36), (x + 130, y + 30), (x + 150, y + 30),
           (x + 162, y + 18), (x + 172, y + 40), (x + 184, y + 30),
           (x + w - 10, y + 30)]
    d.line(pts, fill=RED, width=3, joint="curve")
    d.ellipse([x + w - 26, y + 22, x + w - 10, y + 38], outline=INK, width=2)


def draw_scene_boat(d, x, y, w, h):
    """A small boat on waves. Scene for the Crete migrant arrivals."""
    cx = x + w // 2
    d.polygon([(cx - 46, y + 34), (cx + 46, y + 34), (cx + 30, y + 54),
               (cx - 30, y + 54)], fill=INK)  # hull
    d.line([(cx, y + 10), (cx, y + 34)], fill=INK, width=3)  # mast
    d.polygon([(cx + 3, y + 12), (cx + 3, y + 32), (cx + 30, y + 32)],
              fill=RED)  # sail
    for wy in (y + 60, y + 68):
        d.arc([x + 10, wy - 6, x + 60, wy + 6], 0, 180, fill=INK, width=2)
        d.arc([x + w - 60, wy - 6, x + w - 10, wy + 6], 0, 180,
              fill=INK, width=2)


# ---------------------------------------------------------------- stories
# (region, field, headline) -- every headline verified against wire reports
# published on Sunday 29 November 2026. Numbers are attributed in the text.
STORIES = [
    ("GREECE", "Migration",
     "About 2,000 migrants reach Crete by boat since Friday"),
    ("SPAIN", "Migration",
     "Fourteen dead on migrant boat off Spain's Canary Islands"),
    ("UKRAINE", "War",
     "Russia claims 1,017 drones downed overnight; Kyiv says 101 stopped"),
    ("ISRAEL", "Politics",
     "Netanyahu-Eisenkot unity talks end with no deal"),
    ("TAIWAN", "Elections",
     "DPP wins 10 of 22 local races, flipping six from the KMT"),
    ("PHILIPPINES", "Justice",
     "Duterte faces ICC trial opening on Monday"),
    ("USA", "Technology",
     "Hackers breach US Air Force Cloud One platform"),
    ("BRITAIN", "Defence",
     "US forces repel six drones over a British air base"),
    ("MYANMAR", "War",
     "Myanmar air raids kill at least 70 civilians"),
    ("AFGHANISTAN", "War",
     "Blast near Kunar school kills seven pupils, wounds 90"),
    ("GAZA", "Aid",
     "Israeli strike kills two MSF staff at Gaza clinic"),
    ("DR CONGO", "Health",
     "Ebola passes 12,000 cases in DR Congo; Uganda trials mRNA vaccine"),
    ("RUSSIA", "Weather",
     "Magnitude 6.7 earthquake strikes Russia's Kamchatka"),
    ("USA", "Weather",
     "Magnitude 5.0 quake off California; 90 aftershocks follow"),
    ("USA", "Transport",
     "Weather alerts cover 63 million Americans as travel peaks"),
    ("PAKISTAN", "War",
     "Gunmen kill 11 coal miners in south-western Pakistan"),
    ("IRAQ", "Justice",
     "Iraq jails seven French Islamic State members for life"),
    ("SUDAN", "War",
     "Sudan army retakes Samsour in Blue Nile from the RSF"),
    ("HONDURAS", "Transport",
     "Bus crash kills at least nine in Comayagua, Honduras"),
    ("GEORGIA", "Politics",
     "Thousands rally in Tbilisi for pro-European course"),
    ("ALBANIA", "Politics",
     "Petrol bombs thrown at Tirana protest on Independence Day"),
    ("WORLD", "Labour",
     "Amazon workers strike in 20 countries in global action"),
    ("EUROPE", "Economy",
     "EU budget summit collapses; no deal on 1.78tn euro budget"),
    ("USA", "Finance",
     "Regulators seize United Fidelity Bank, biggest US failure since 2024"),
    ("WORLD", "Finance",
     "Bitcoin ETFs post record 5.5bn dollar November outflow"),
    ("BELGIUM", "Technology",
     "Google halts Belgian AI data centre after illegal build order"),
    ("JAPAN", "Technology",
     "New Balance Japan breach exposes 3.7m customer records"),
    ("USA", "Culture",
     "Beach Boys co-founder Mike Love dies aged 85"),
    ("QATAR", "Sport",
     "Antonelli wins Qatar GP as Mercedes finish one-two"),
    ("SPAIN", "Sport",
     "Fernandez wins Valencia MotoGP finale; Marquez second"),
    ("ITALY", "Sport",
     "Musetti puts Italy ahead in Davis Cup final v Spain"),
    ("SOUTH AMERICA", "Sport",
     "Palmeiras win fourth Copa Libertadores, 1-0 in Montevideo"),
    ("ENGLAND", "Sport",
     "Arsenal host Man City in top-of-table Premier League clash"),
    ("SPAIN", "Sport",
     "Alaves stun Real Madrid 2-1; Bellingham sent off"),
    ("INDIA", "Politics",
     "India plans to raise Lok Sabha seats by 50 percent"),
    ("TAIWAN", "Energy",
     "Taiwan votes to drop nuclear-free policy, reopen nuclear power"),
    ("CHINA", "Defence",
     "China flies 33 jets, sails 12 ships around Taiwan"),
    ("MEXICO", "Diplomacy",
     "Sheinbaum calls US DEA cartel tip lines clear meddling"),
    ("PUERTO RICO", "Politics",
     "Thousands protest living costs and power bills in San Juan"),
    ("SOUTH SUDAN", "Elections",
     "South Sudan extends voter registration seven days to 5 Dec"),
    ("TURKEY", "Climate",
     "COP31 ends in Antalya with no fossil fuels in final text"),
    ("BRITAIN", "Technology",
     "DWP deploys extra helpline staff after cyber attack"),
    ("PERU", "Weather",
     "El Nino floods leave Piura waist-deep; 2,000 families hit"),
    ("AUSTRALIA", "Elections",
     "Coalition projected to win Victorian state election"),
    ("GERMANY", "Politics",
     "SPD youth challenge party leadership at congress"),
    ("BRITAIN", "Politics",
     "Downing Street shelves plan to strip Mandelson of peerage"),
    ("USA", "Politics",
     "Congress returns facing 11 December funding deadline"),
]

TIMELINE = [
    ("00-06 UTC", "Night: Russia reports 1,017 drones downed; Kyiv says 101 of 140 stopped"),
    ("06-12 UTC", "Morning: Spain votes; Taiwan counts local results; Crete rescues continue"),
    ("12-18 UTC", "Afternoon: Pakistan announces Saudi deployment; Antonelli wins in Qatar"),
    ("18-24 UTC", "Evening: Spain exit polls put PP and Vox near a majority; Swiss vote confirmed"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 26  # margin

    # ---- masthead ------------------------------------------------------
    f_mast = font(SERIF_B, 58)
    d.text((W // 2, 12), "THE DAILY LEDGER", font=f_mast, fill=INK,
           anchor="ma")
    d.line([(mx, 86), (W - mx, 86)], fill=INK, width=2)
    d.line([(mx, 90), (W - mx, 90)], fill=INK, width=1)

    # ---- dateline bar: the date, prominent ------------------------------
    f_date = font(SANS_B, 21)
    d.text((mx, 98), "SUNDAY 29 NOVEMBER 2026", font=f_date, fill=RED)
    f_meta = font(SANS, 13)
    d.text((W - mx, 100), "50 stories from one day  |  World edition",
           font=f_meta, fill=INK, anchor="ra")
    d.line([(mx, 128), (W - mx, 128)], fill=INK, width=2)

    # ---- UTC timeline strip --------------------------------------------
    ty, th = 138, 52
    d.rectangle([mx, ty, W - mx, ty + th], fill=INK)
    seg_w = (W - 2 * mx) // 4
    f_tl = font(SANS_B, 10)
    f_tx = font(SANS, 10)
    for i, (label, text) in enumerate(TIMELINE):
        x0 = mx + i * seg_w
        if i:
            d.line([(x0, ty + 6), (x0, ty + th - 6)], fill=(120, 114, 104),
                   width=1)
        d.text((x0 + 8, ty + 6), label, font=f_tl, fill=(232, 214, 170))
        for j, line in enumerate(wrap(d, text, f_tx, seg_w - 16)):
            d.text((x0 + 8, ty + 22 + j * 13), line, font=f_tx,
                   fill=(245, 240, 228))

    # ---- lead stories ----------------------------------------------------
    ly = 202
    # Lead 1: Spain election, left two thirds
    f_kick = font(SANS_B, 12)
    d.text((mx, ly), "SPAIN DECIDES", font=f_kick, fill=RED)
    f_lead = font(SERIF_B, 27)
    lead1 = "Spain votes in a snap election with the right eyeing power"
    y = ly + 20
    for line in wrap(d, lead1, f_lead, 590):
        d.text((mx, y), line, font=f_lead, fill=INK)
        y += 33
    f_deck = font(SANS, 13)
    deck1 = ("Polls put Alberto Núñez Feijóo's People's Party ahead, and "
             "turnout by 6pm was the highest in 40 years. Exit polls put "
             "the PP and Vox within reach of a majority.")
    y += 2
    for line in wrap(d, deck1, f_deck, 590):
        d.text((mx, y), line, font=f_deck, fill=INK)
        y += 17
    # Lead 2 and 3: right column
    rx = 660
    d.line([(rx - 16, ly), (rx - 16, ly + 128)], fill=LIGHT_RULE, width=1)
    d.text((rx, ly), "THE GULF", font=f_kick, fill=RED)
    f_l2 = font(SERIF_B, 17)
    y = ly + 20
    for line in wrap(d, "Pakistan sends troops to Saudi Arabia",
                     f_l2, W - mx - rx):
        d.text((rx, y), line, font=f_l2, fill=INK)
        y += 21
    f_d2 = font(SANS, 11)
    for line in wrap(d, "Islamabad says the deployment is defensive, after "
                     "Houthi missile and drone attacks intensified.",
                     f_d2, W - mx - rx):
        d.text((rx, y), line, font=f_d2, fill=GREY)
        y += 14
    y += 8
    d.text((rx, y), "SWITZERLAND", font=f_kick, fill=RED)
    y += 18
    for line in wrap(d, "Swiss voters narrowly approve easing arms export "
                     "rules.", f_d2, W - mx - rx):
        d.text((rx, y), line, font=f_d2, fill=INK)
        y += 14
    d.line([(mx, 340), (W - mx, 340)], fill=INK, width=2)

    # ---- the day in brief: 47 stories in four columns -------------------
    f_sec = font(SANS_B, 12)
    d.text((mx, 350), "THE DAY IN BRIEF", font=f_sec, fill=INK)
    d.text((W - mx, 350), "47 more stories, region and field on each",
           font=f_sec, fill=GREY, anchor="ra")
    d.line([(mx, 370), (W - mx, 370)], fill=LIGHT_RULE, width=1)

    cols = 4
    col_w = (W - 2 * mx - (cols - 1) * 14) // cols
    f_tag = font(SANS_B, 8)
    f_head = font(SANS_B, 11)
    cy = 378
    grid_limit = 862  # stories must end above this line; scenes follow
    # Measure each story, then flow them across columns, never overflowing.
    measured = []
    for region, field, head in STORIES:
        lines = wrap(d, head, f_head, col_w)[:2]
        assert len(wrap(d, head, f_head, col_w)) <= 2, head
        measured.append((region, field, lines, 12 + 13 * len(lines) + 2))
    col_tops = []
    idx = 0
    for c in range(cols):
        cx = mx + c * (col_w + 14)
        y = cy
        while idx < len(measured) and y + measured[idx][3] <= grid_limit:
            region, field, lines, h = measured[idx]
            d.text((cx, y), f"{region} / {field}", font=f_tag, fill=RED)
            for j, line in enumerate(lines):
                d.text((cx, y + 12 + j * 13), line, font=f_head, fill=INK)
            y += h
            idx += 1
        col_tops.append(y)
    assert idx == len(measured), f"{len(measured) - idx} stories did not fit"
    grid_bottom = max(col_tops)
    for c in range(1, cols):
        cx = mx + c * (col_w + 14)
        d.line([(cx - 8, cy), (cx - 8, grid_bottom)], fill=LIGHT_RULE,
               width=1)
    d.line([(mx, grid_bottom + 6), (W - mx, grid_bottom + 6)],
           fill=INK, width=2)

    # ---- vector scenes ----------------------------------------------------
    sy = grid_bottom + 18
    f_cap = font(SANS, 10)
    scenes = [
        (draw_scene_ballot, "Spain votes: ballot box, Madrid"),
        (draw_scene_racecar, "Qatar GP: Antonelli leads a Mercedes 1-2"),
        (draw_scene_quake, "California: magnitude 5.0, 90 aftershocks"),
        (draw_scene_boat, "Crete: about 2,000 arrive by boat since Friday"),
    ]
    for c, (fn, cap) in enumerate(scenes):
        cx = mx + c * (col_w + 14)
        fn(d, cx, sy, col_w, 76)
        for j, line in enumerate(wrap(d, cap, f_cap, col_w)):
            d.text((cx, sy + 74 + j * 13), line, font=f_cap, fill=GREY)

    # ---- footer ------------------------------------------------------------
    fy = H - 26
    d.line([(mx, fy - 8), (W - mx, fy - 8)], fill=LIGHT_RULE, width=1)
    f_foot = font(SANS, 10)
    d.text((mx, fy), "Compiled from wire reports published Sunday 29 "
           "November 2026.", font=f_foot, fill=GREY)
    d.text((W - mx, fy), "The Daily Ledger", font=f_foot, fill=GREY,
           anchor="ra")

    img.save("/tmp/entry-draft.png", optimize=True)
    print("saved /tmp/entry-draft.png")


if __name__ == "__main__":
    main()
