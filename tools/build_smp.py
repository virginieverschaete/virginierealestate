#!/usr/bin/env python3
"""Hidden (unlisted, noindex) page: new-build apartments in São Martinho do Porto, EN and PT.
Output: sao-martinho-apartments-p3x9d/index.html (EN) and .../pt/index.html (PT).
Only available units are shown. Not linked from the site, not in the sitemap.
Project name must NOT appear publicly."""
import os, html, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "sao-martinho-apartments-p3x9d"
MAPS = ""  # Google Maps link of the project; button appears as soon as this is filled in
WA = "351920445059"

# Available units (price list Sept 2026; sold: E, I, J, N, O)
# unit, block, type-key, level, net, gross, balcony, contract, parking, price, seaview
U = [
    ("B", "A", "T1", 0, 44.15, 52.28, 14.06, 66.34, 1, 250000, False),
    ("C", "A", "T1", 0, 44.15, 52.28, 12.49, 64.77, 1, 250000, False),
    ("K", "B", "T1", 0, 44.15, 52.28, 14.06, 66.34, 1, 250000, False),
    ("F", "A", "T1", 1, 44.15, 52.28, 13.12, 65.40, 1, 260000, False),
    ("G", "A", "T1", 1, 44.15, 52.28, 13.12, 65.40, 1, 260000, False),
    ("D", "A", "T2", 0, 100.32, 118.59, 63.12, 181.71, 2, 550000, False),
    ("H", "A", "T2R", 1, 100.32, 118.59, 65.67, 184.26, 3, 630000, False),
    ("M", "B", "T2R", 1, 100.32, 118.59, 65.67, 184.26, 2, 660000, True),
    ("A", "A", "T3", 0, 123.31, 144.52, 63.35, 207.87, 3, 590000, False),
    ("L", "B", "T3", 0, 123.31, 144.52, 63.35, 207.87, 3, 595000, False),
    ("P", "B", "T3R", 1, 123.31, 146.42, 72.57, 218.99, 2, 760000, True),
]

# plans per type (and per floor for T1); captions refer to the example unit drawn
PLANS = {
    ("T1", 0): [("plan_t1.jpg", "furnished"), ("arch_t1_AC.jpg", "ground")],
    ("T1", 1): [("plan_t1.jpg", "furnished"), ("arch_t1_BN.jpg", "first")],
    ("T2", 0): [("plan_t2.jpg", "furnished"), ("arch_t2_AD.jpg", "ground")],
    ("T2R", 1): [("plan_t2.jpg", "furnished"), ("arch_t2r_AH.jpg", "first"), ("roof_t2.jpg", "roof")],
    ("T3", 0): [("plan_t3.jpg", "furnished"), ("arch_t3_AA.jpg", "ground")],
    ("T3R", 1): [("plan_t3.jpg", "furnished"), ("arch_t3r_AE.jpg", "first"), ("roof_t3.jpg", "roof")],
}

TYPES = ["T1", "T2", "T2R", "T3", "T3R"]
BROCH = {"T1": "Sao-Martinho-do-Porto_T1.pdf", "T2": "Sao-Martinho-do-Porto_T2.pdf", "T2R": "Sao-Martinho-do-Porto_T2.pdf",
         "T3": "Sao-Martinho-do-Porto_T3.pdf", "T3R": "Sao-Martinho-do-Porto_T3.pdf"}
IMG = {"T1": "r_living.jpg", "T2": "r_dining.jpg", "T2R": "r_rooftop.jpg", "T3": "r_kitchen.jpg", "T3R": "r_bedroom_sea.jpg"}

T = {
"en": dict(lang="en", other_label="Português", title="New-build apartments in São Martinho do Porto | Virginie Real Estate",
  eyebrow="São Martinho do Porto · Silver Coast", h1="New-build apartments in São Martinho do Porto",
  intro=["A small, contemporary residential project of 16 apartments in two buildings, with a shared swimming pool and landscaped gardens. Light stone façades, large glass sliding doors and generous balconies bring the Silver Coast light inside.",
         "Choose a one-, two- or three-bedroom apartment, or one of the first-floor apartments with a private rooftop terrace and private pool."],
  facts=[("End 2027", "Expected completion"), ("{n}", "Apartments available")],
  map_btn="Open in Google Maps", all_btn="Brochure – all apartments", pay_btn="Payment plan",
  pay_t="Payment plan", pay_p="You pay in stages as construction progresses:",
  stages=[("2.5%", "Reservation", "Reserves the apartment for 2 months."), ("22.5%", "Signing of the CPCV", "Promissory purchase and sale agreement."),
          ("25%", "Building structure completed", ""), ("25%", "Apartment structure completed", "Including installation of kitchen, bathrooms and interior doors."),
          ("15%", "Finishes applied", "Communal interior and exterior finishing works."), ("10%", "Deed (escritura) and keys", "Final balance at the deed and handover of the keys.")],
  pay_note="All payments are milestone-based and subject to the terms of the CPCV.",
  types={"T1": ("T1", "One-bedroom apartment", "A bright apartment with an open kitchen and living area, a walk-in dressing room and a private balcony. Access to the shared swimming pool."),
         "T2": ("T2", "Two-bedroom apartment", "A large open-plan kitchen, dining and living area, a main bedroom with walk-in dressing room, two bathrooms and a balcony of more than 60 m². Access to the shared swimming pool."),
         "T2R": ("T2 rooftop", "Two-bedroom apartment with private rooftop", "The two-bedroom layout on the first floor, with a private rooftop: a large terrace with barbecue area and your own swimming pool. Shared pool access is included as well."),
         "T3": ("T3", "Three-bedroom apartment", "Three bedrooms, two bathrooms plus a guest toilet, a main bedroom with walk-in dressing room and a spacious kitchen and living area opening onto a balcony of more than 60 m². Access to the shared swimming pool."),
         "T3R": ("T3 rooftop", "Three-bedroom apartment with private rooftop", "The three-bedroom layout on the first floor, with a private rooftop terrace, barbecue area and private swimming pool. Shared pool access is included as well.")},
  broch="Brochure (PDF, English)", avail="{n} available", unit="Apartment",
  floor={0: "Ground floor", 1: "First floor"}, net="Net area", balcony="Balcony", contract="Contractual area", parking="Parking",
  roof_l="Private rooftop", roof_v="terrace 110.92 m² · pool 20.54 m²", sea="Sea view from the rooftop",
  plan_cap={"furnished": "Example layout, furnished", "ground": "Architectural plan, ground floor", "first": "Architectural plan, first floor", "roof": "Rooftop terrace with private pool"},
  plan_note="The plans show the layout of this type. Depending on its position, the layout of an apartment can be mirrored.",
  gal_t="Interiors", note="Prices and availability according to the price list of September 2026 and subject to change; please ask for the latest status. Visualisations and plans are illustrative; furniture and decoration are not included.",
  c_t="Interested in one of the apartments?", c_p="I'm happy to send more information, answer your questions or plan a visit. I reply within 24 hours.",
  wa_msg="Hello Virginie, I'd like more information about the new apartments in São Martinho do Porto.", view="View plan"),
"pt": dict(lang="pt-PT", other_label="English", title="Apartamentos novos em São Martinho do Porto | Virginie Real Estate",
  eyebrow="São Martinho do Porto · Costa de Prata", h1="Apartamentos novos em São Martinho do Porto",
  intro=["Um pequeno empreendimento contemporâneo de 16 apartamentos em dois edifícios, com piscina comum e jardins. Fachadas em pedra clara, grandes portas de vidro de correr e varandas generosas deixam entrar a luz da Costa de Prata.",
         "Escolha um T1, T2 ou T3, ou um dos apartamentos no 1.º andar com terraço rooftop privado e piscina privada."],
  facts=[("Final de 2027", "Conclusão prevista"), ("{n}", "Apartamentos disponíveis")],
  map_btn="Abrir no Google Maps", all_btn="Brochura – todos os apartamentos", pay_btn="Plano de pagamento",
  pay_t="Plano de pagamento", pay_p="O pagamento é feito por fases, à medida que a obra avança:",
  stages=[("2,5%", "Reserva", "Reserva o apartamento durante 2 meses."), ("22,5%", "Assinatura do CPCV", "Contrato-promessa de compra e venda."),
          ("25%", "Estrutura do edifício concluída", ""), ("25%", "Estrutura do apartamento concluída", "Inclui a instalação da cozinha, casas de banho e portas interiores."),
          ("15%", "Acabamentos aplicados", "Acabamentos interiores e exteriores das zonas comuns."), ("10%", "Escritura e entrega das chaves", "Pagamento final na escritura e entrega das chaves.")],
  pay_note="Todos os pagamentos estão ligados às fases da obra e sujeitos às condições do CPCV.",
  types={"T1": ("T1", "Apartamento T1", "Apartamento luminoso com cozinha aberta para a sala, closet e varanda privada. Acesso à piscina comum."),
         "T2": ("T2", "Apartamento T2", "Ampla cozinha, sala de jantar e sala de estar em open space, suite com closet, duas casas de banho e varanda com mais de 60 m². Acesso à piscina comum."),
         "T2R": ("T2 rooftop", "Apartamento T2 com rooftop privado", "A tipologia T2 no 1.º andar, com rooftop privado: um grande terraço com zona de churrasco e piscina privada. Inclui também acesso à piscina comum."),
         "T3": ("T3", "Apartamento T3", "Três quartos, duas casas de banho e um WC social, suite com closet e uma ampla cozinha e sala com acesso a uma varanda com mais de 60 m². Acesso à piscina comum."),
         "T3R": ("T3 rooftop", "Apartamento T3 com rooftop privado", "A tipologia T3 no 1.º andar, com terraço rooftop privado, zona de churrasco e piscina privada. Inclui também acesso à piscina comum.")},
  broch="Brochura (PDF, inglês)", avail="{n} disponível|{n} disponíveis", unit="Fração",
  floor={0: "Rés-do-chão", 1: "1.º andar"}, net="Área útil", balcony="Varanda", contract="Área contratual", parking="Estacionamento",
  roof_l="Rooftop privado", roof_v="terraço 110,92 m² · piscina 20,54 m²", sea="Vista mar a partir do rooftop",
  plan_cap={"furnished": "Exemplo de layout, mobilado", "ground": "Planta de arquitetura, rés-do-chão", "first": "Planta de arquitetura, 1.º andar", "roof": "Terraço rooftop com piscina privada"},
  plan_note="As plantas mostram a tipologia. Consoante a posição, a planta de um apartamento pode ser espelhada.",
  gal_t="Interiores", note="Preços e disponibilidade de acordo com a tabela de setembro de 2026, sujeitos a alteração; peça a situação mais recente. As imagens e plantas são meramente ilustrativas; mobiliário e decoração não incluídos.",
  c_t="Interessado num dos apartamentos?", c_p="Terei todo o gosto em enviar mais informação, responder às suas perguntas ou marcar uma visita. Respondo no prazo de 24 horas.",
  wa_msg="Olá Virginie, gostaria de receber mais informação sobre os apartamentos novos em São Martinho do Porto.", view="Ver planta"),
}

CSS = open(os.path.join(ROOT, "tools", "build_obidos.py")).read().split('CSS = """', 1)[1].split('"""', 1)[0] + """
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.paycard{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,5vw,64px);align-items:start}
.tnav{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.tnav a{font:500 12px var(--body);letter-spacing:.14em;text-transform:uppercase;text-decoration:none;color:var(--ink);border:1px solid var(--line);padding:10px 16px;background:#fff}
.tnav a:hover{border-color:var(--gold)}
.tsec{border-top:1px solid var(--line)}
.thead{display:grid;grid-template-columns:5fr 6fr;gap:clamp(30px,5vw,64px);align-items:center}
.thead img{width:100%;height:auto;display:block}
.units{display:grid;gap:26px;margin-top:44px}
.unit{border:1px solid var(--line);background:#fff;padding:clamp(20px,3vw,32px)}
.uhead{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:10px;border-bottom:1px solid var(--line);padding-bottom:14px}
.uhead h3{font-size:26px}.uhead .pr{font:400 26px var(--display);color:var(--ink)}
.specs{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px 24px;margin:18px 0 6px;font-size:15px}
.specs span{display:block;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold-text)}
.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;margin-top:18px}
.plans a{display:block;text-decoration:none;color:var(--text)}
.plans img{width:100%;height:200px;object-fit:contain;background:#faf8f3;border:1px solid var(--line);display:block}
.plans figcaption{font-size:13px;margin-top:6px}
.gal{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:30px}
.gal img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}
@media (max-width:960px){.paycard,.thead{grid-template-columns:1fr}.gal{grid-template-columns:1fr 1fr}}
"""

def eur(v, L): s = f"{v:,.0f}".replace(",", " " if L == "pt-PT" else ","); return f"{s} €" if L == "pt-PT" else f"€{s}"
def m2(v, L): s = f"{v:.2f}"; return (s.replace(".", ",") if L == "pt-PT" else s) + " m²"

def page(k, depth):
    d = T[k]; up = "../" * depth; L = d["lang"]; e = html.escape
    site = up + "../"
    n_total = len(U)
    facts = "".join(f"<div><strong>{e(a.format(n=n_total))}</strong><span>{e(b)}</span></div>" for a, b in d["facts"])
    btns = ""
    if MAPS: btns += f'<a class="btn solid" href="{MAPS}" target="_blank" rel="noopener">{e(d["map_btn"])} →</a>'
    btns += f'<a class="btn" href="{up}files/Sao-Martinho-do-Porto_All-apartments.pdf" target="_blank" rel="noopener">{e(d["all_btn"])} ↓</a>'
    btns += f'<a class="btn" href="#payment">{e(d["pay_btn"])}</a>'
    tnav = "".join(f'<a href="#{t.lower()}">{e(d["types"][t][0])}</a>' for t in TYPES)
    stages = "".join(f'<li><b>{p}</b><span><strong style="color:var(--ink);font-weight:500">{e(t)}</strong>{("<br>" + e(x)) if x else ""}</span></li>' for p, t, x in d["stages"])
    secs = ""
    for i, t in enumerate(TYPES):
        short, title, desc = d["types"][t]
        us = [u for u in U if u[2] == t]
        if not us: continue
        cnt = d["avail"]
        cnt = (cnt.split("|")[0] if len(us) == 1 else cnt.split("|")[-1]).format(n=len(us))
        cards = ""
        for (un, bl, ty, lv, net, gross, bal, con, park, price, sea) in us:
            specs = [(d["net"], m2(net, L)), (d["balcony"], m2(bal, L)), (d["contract"], m2(con, L)), (d["parking"], str(park))]
            if t.endswith("R"): specs.append((d["roof_l"], d["roof_v"]))
            if sea: specs.append(("", d["sea"]))
            sp = "".join(f"<div><span>{e(a)}</span>{e(b)}</div>" if a else f"<div><span>&nbsp;</span>{e(b)}</div>" for a, b in specs)
            plans = "".join(f'<figure><a href="{up}img/{f}" target="_blank" rel="noopener"><img src="{up}img/{f}" alt="{e(d["plan_cap"][c])}" loading="lazy"><figcaption>{e(d["plan_cap"][c])} ↗</figcaption></a></figure>' for f, c in PLANS[(t, lv)])
            cards += f'''<article class="unit"><div class="uhead"><h3>{e(d["unit"])} {bl}-{un} · {e(d["floor"][lv])}</h3><div class="pr">{eur(price, L)}</div></div>
<div class="specs">{sp}</div><div class="plans">{plans}</div></article>'''
        bg = "" if i % 2 else " cream"
        secs += f'''<section class="tsec{bg}" id="{t.lower()}"><div class="wrap">
<div class="thead"><div><div class="eyebrow">{e(short)} · {e(cnt)}</div><h2>{e(title)}</h2><p class="lead">{e(desc)}</p>
<div class="btns"><a class="btn solid" href="{up}files/{BROCH[t]}" target="_blank" rel="noopener">{e(d["broch"])} ↓</a></div></div>
<img src="{up}img/{IMG[t]}" alt="{e(title)}" loading="lazy"></div>
<div class="units">{cards}</div>
<p class="small">{e(d["plan_note"])}</p>
</div></section>'''
    gal = "".join(f'<img src="{up}img/{f}" alt="" loading="lazy">' for f in ["r_living.jpg", "r_kitchen.jpg", "r_bedroom.jpg", "r_bath1.jpg", "r_balcony.jpg", "r_pool.jpg"])
    other = "pt/" if k == "en" else "../"
    wa = f"https://wa.me/{WA}?text=" + urllib.parse.quote(d["wa_msg"])
    return f"""<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>{e(d['title'])}</title>
<link rel="icon" href="{site}img/favicon.svg" type="image/svg+xml">
<style>{CSS.replace('{F}', site)}</style>
</head>
<body>
<header><div class="wrap bar"><a href="{site}"><img src="{site}img/logo-main.svg" alt="Virginie Real Estate" width="190" height="50"></a><a class="lang" href="{other}">{e(d['other_label'])}</a></div></header>

<section class="hero cream"><div class="wrap hero-grid">
<div>
<div class="eyebrow">{e(d['eyebrow'])}</div>
<h1>{e(d['h1'])}</h1>
{''.join(f'<p>{e(p)}</p>' for p in d['intro'])}
<div class="facts">{facts}</div>
<div class="btns">{btns}</div>
<div class="tnav">{tnav}</div>
</div>
<img src="{up}img/r_aerial.jpg" alt="{e(d['h1'])}">
</div></section>

<section id="payment"><div class="wrap paycard">
<div><div class="eyebrow">{e(d['pay_t'])}</div><h2>{e(d['pay_t'])}</h2><p class="lead">{e(d['pay_p'])}</p><p class="small">{e(d['pay_note'])}</p></div>
<ul class="stages" style="margin-top:0">{stages}</ul>
</div></section>

{secs}

<section class="cream"><div class="wrap">
<div class="eyebrow">{e(d['gal_t'])}</div>
<div class="gal">{gal}</div>
<p class="note">{e(d['note'])}</p>
</div></section>

<section class="contact"><div class="wrap">
<div class="eyebrow">Virginie Real Estate</div>
<h2>{e(d['c_t'])}</h2>
<p class="lead">{e(d['c_p'])}</p>
<p style="margin-top:14px"><a href="tel:+351920445059">+351 920 445 059</a> · <a href="mailto:info@virginierealestate.com">info@virginierealestate.com</a></p>
<div class="ctas"><a class="btn gold" href="{wa}" target="_blank" rel="noopener">WhatsApp →</a><a class="btn" href="tel:+351920445059">+351 920 445 059</a></div>
</div></section>
<footer>© Virginie Real Estate · virginierealestate.com</footer>
</body>
</html>
"""

out = os.path.join(ROOT, SLUG)
os.makedirs(os.path.join(out, "pt"), exist_ok=True)
open(os.path.join(out, "index.html"), "w").write(page("en", 0))
open(os.path.join(out, "pt", "index.html"), "w").write(page("pt", 1))
print("built", SLUG)
