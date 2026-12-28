#!/usr/bin/env python3
"""Fiche catalogue d'un module (11 pages, 4:5), à la charte AIEB, en HTML prêt pour l'impression PDF.

    python3 tools/fiche_module.py <site>/data/modules/t008a1.json <sortie.html> [--site <dépôt du site>]

Le texte vient du JSON du module sur le site (source unique) ; le dessin vient de dessins.py du site.
L'impression en PDF se fait avec Chromium : node tools/imprimer_pdf.mjs <sortie.html> "<dossier>/MODULE <CODE>-<Titre>-V<MMAA>.pdf".
Dépendances Python : qrcode (python3 -m pip install qrcode).
"""
import argparse, base64, html, io, json, sys
from pathlib import Path
import qrcode, qrcode.image.svg

ap = argparse.ArgumentParser()
ap.add_argument("module"); ap.add_argument("sortie"); ap.add_argument("--site", default=None)
a = ap.parse_args()
m = json.loads(Path(a.module).read_text("utf-8"))
site = Path(a.site) if a.site else Path(a.module).resolve().parents[2]
sys.path.insert(0, str(site))
from dessins import illustration  # noqa: E402

def e(t):
    """Échappe et garde « ? », « : », « ! » collés au mot précédent (espace insécable)."""
    return html.escape(t).replace(" ?", "&nbsp;?").replace(" :", "&nbsp;:").replace(" !", "&nbsp;!").replace("« ", "«&nbsp;").replace(" »", "&nbsp;»")


URL = f"https://aiendlessbootcamp.github.io/modules/{m['code'].lower()}.html?utm_source=fiche&utm_campaign={m['code'].lower()}"
FAMILLE = {"technique": "TECHNICAL", "entreprise": "ENTERPRISE", "education": "EDUCATION"}[m["famille"]]
QUESTIONS = {
    "T008A1": "Comment une donnée traverse-t-elle le monde, du câble jusqu’à l’application ?",
    "T008A2": "Comment rendre le réseau d’une entreprise segmenté, fiable et sans fil ?",
    "T008A3": "Comment router, sécuriser et automatiser le réseau d’une entreprise ?",
}


def b64(p):
    return base64.b64encode(Path(p).read_bytes()).decode()


def qr_svg(url):
    q = qrcode.QRCode(border=1, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url); q.make(fit=True)
    buf = io.BytesIO(); q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(buf)
    return buf.getvalue().decode().split("?>", 1)[-1]


POL = site / "assets/polices"
LOGO = b64(site / "assets/monogramme-blanc.png")
QR = qr_svg(URL)
DESSIN = illustration(m["code"])
titre_en = m["titre_en"].upper()

css = f"""
@font-face{{font-family:SG;src:url(data:font/ttf;base64,{b64(POL/'SpaceGrotesk-Bold.ttf')})}}
@font-face{{font-family:IN;src:url(data:font/ttf;base64,{b64(POL/'Inter-Regular.ttf')})}}
@font-face{{font-family:IN;font-weight:600;src:url(data:font/ttf;base64,{b64(POL/'Inter-SemiBold.ttf')})}}
@page{{size:1080px 1350px;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:IN,Arial,sans-serif;color:#fff}}
.p{{width:1080px;height:1350px;position:relative;overflow:hidden;page-break-after:always;padding:84px 80px;
  background:radial-gradient(circle at 92% 6%,#1F4BDB 0,transparent 42%),linear-gradient(170deg,#0A41E6,#0637D2 50%,#01228A)}}
.p:last-child{{page-break-after:auto}}
.marque img{{height:66px}}
.marque b{{display:block;font:600 22px IN;letter-spacing:.06em;margin-top:14px}}
.marque i{{display:block;font:700 44px SG;font-style:normal;color:#FF7E00;letter-spacing:.02em;margin-top:2px}}
.marque i:after{{content:"";display:block;width:44px;height:6px;background:#fff;margin-top:14px;border-radius:3px}}
.visuel{{position:absolute;right:80px;top:84px;width:440px;height:248px;border-radius:26px;
  --da:#fff;--db:#FFB35F;--dc:#4F78F0;--dd:#01228A;background:radial-gradient(rgba(255,255,255,.13) 1.5px,transparent 2px) 0 0/22px 22px,#01228A;box-shadow:0 30px 60px -30px rgba(0,0,0,.6)}}
.visuel svg{{width:100%;height:100%}}
.dessin .fa{{fill:var(--da)}}.dessin .fb{{fill:var(--db)}}.dessin .fc{{fill:var(--dc)}}.dessin .fd{{fill:var(--dd)}}.dessin .ft{{fill:#0F1E3D}}
.dessin :is(.sa,.sb,.sc,.sd){{fill:none;stroke-linecap:round;stroke-linejoin:round}}
.dessin .sa{{stroke:var(--da)}}.dessin .sb{{stroke:var(--db)}}.dessin .sc{{stroke:var(--dc)}}.dessin .sd{{stroke:var(--dd)}}
.dessin text{{font-family:SG}}
.mod{{margin-top:150px;font:400 34px SG;letter-spacing:.01em;color:#E3EBFF}}
.mod b{{display:block;font:700 40px SG;color:#fff;margin-top:6px;line-height:1.12}}
h2{{font:700 40px SG;letter-spacing:.03em;margin-top:70px;padding-bottom:22px;border-bottom:2px solid rgba(255,255,255,.75)}}
.mod+h2{{margin-top:56px}}
.chapo{{font:400 27px/1.5 IN;color:#E3EBFF;margin-top:22px}}
.liste{{margin-top:38px}}
.liste div{{margin-bottom:34px;font:400 26px/1.45 IN;color:#E3EBFF}}
.liste div b{{display:block;font:600 27px/1.35 IN;color:#fff}}
.liste div span{{color:#FFB35F;font-weight:600;margin-right:10px}}
.pied{{position:absolute;left:80px;right:80px;bottom:74px;padding-top:26px;border-top:2px solid rgba(255,255,255,.75);font:600 24px IN;letter-spacing:.04em}}
.qr{{position:absolute;right:80px;bottom:150px;width:210px;height:210px;background:#fff;border-radius:22px;padding:14px}}
.qr svg{{width:100%;height:100%}}
.badges{{position:absolute;left:80px;bottom:160px;display:grid;gap:20px}}
.badge{{display:flex;align-items:stretch;gap:12px}}
.badge em{{font:700 44px SG;font-style:normal;color:#0F1E3D;background:#FFB35F;border-radius:14px;padding:14px 22px;min-width:150px;text-align:center}}
.badge span{{background:#FFB35F;color:#0F1E3D;border-radius:14px;padding:16px 22px;font:600 24px IN;width:420px}}
.badge span small{{display:block;font:600 16px IN;letter-spacing:.04em;margin-top:4px}}
.serie{{display:flex;gap:18px;margin-top:40px}}
.serie div{{flex:1;border-radius:18px;padding:22px;background:rgba(255,255,255,.1);font:400 22px/1.4 IN;color:#E3EBFF}}
.serie div.ici{{background:#FFB35F;color:#0F1E3D}}
.serie b{{display:block;font:700 28px SG;margin-bottom:6px}}
"""

TETE = f'<div class="marque"><img src="data:image/png;base64,{LOGO}" alt=""><b>AI ENDLESS BOOTCAMP</b><i>{FAMILLE}</i></div><div class="visuel">{DESSIN}</div>'
MOD = f'<p class="mod">MODULE {m["code"]} —<b>{e(titre_en)}</b></p>'
QRP = "SCANNEZ LE CODE QR POUR DÉCOUVRIR LE MODULE"


def page(corps, pied=QRP, qr=False):
    return f'<section class="p">{TETE}{corps}{f"<div class=qr>{QR}</div>" if qr else ""}<p class="pied">{pied}</p></section>'


def liste(items):
    return '<div class="liste">' + "".join(f"<div><b><span>{k:02d}</span>{e(t)}</b>{e(x)}</div>" for k, (t, x) in enumerate(items, 1)) + "</div>"


P = []
P.append(page(f'{MOD}<p class="chapo">{e(QUESTIONS.get(m["code"], m["resume"]))}</p>'
              f'<div class="badges"><div class="badge"><em>{len(m["ateliers"]):02d}</em><span>ATELIERS INTERACTIFS<small>AVEC UN MENTORING SUR MESURE</small></span></div>'
              f'<div class="badge"><em>{m["heures"]}H</em><span>D’APPRENTISSAGE PRATIQUE<small>AVEC DES CAS PRATIQUES ADAPTÉS</small></span></div></div>', qr=True))
P.append(page('<h2>NOTRE PHILOSOPHIE</h2><p class="chapo">APPRENDRE • PRATIQUER • CONTRIBUER</p>'
              '<p class="chapo">Apprendre par la pratique et contribuer à bâtir des solutions qui améliorent l’économie locale.</p>'
              '<p class="chapo">Notre philosophie repose entièrement sur la pratique. Ici, l’objectif principal n’est pas d’obtenir une certification sur papier, mais de vous offrir un véritable accompagnement personnalisé pour construire des compétences réelles et directement applicables dans le monde réel et professionnel.</p>',
              "NOUS SERONS RAVIS DE VOUS ACCOMPAGNER"))
P.append(page('<h2>INSCRIPTION</h2>' + liste([
    ("Prise de contact directe avec l’organisateur", "Pour valider la disponibilité des places sur la session visée."),
    ("Règlement des frais de participation", "Via les canaux de paiement mobiles ou directs qui vous seront indiqués."),
    ("Intégration immédiate à l’espace de travail", "Réception des premières ressources officielles de préparation.")]), qr=True))
P.append(page(MOD + '<h2>SOMMAIRE</h2>' + liste([(f"Atelier {k:02d}", a_["titre"]) for k, a_ in enumerate(m["ateliers"], 1)]).replace('<span>', '<span style="display:none">')))
P.append(page(MOD + '<h2>OBJECTIFS</h2>' + liste([tuple(o.split(" : ", 1)) if " : " in o else (o, "") for o in m["objectifs"]])))
for a_ in m["ateliers"]:
    P.append(page(MOD + f'<h2>{e(a_["titre"].upper())}</h2>' + liste([(p["titre"], p["texte"]) for p in a_["points"]])))
fin = {"T008A1": "Orientation vers T008A2, Commutation, routage et sans-fil (CCNA 2).",
       "T008A2": "Orientation vers T008A3, Réseaux d’entreprise, sécurité et automatisation (CCNA 3).",
       "T008A3": "Orientation vers l’examen CCNA 200-301 de Cisco et les parcours réseaux avancés."}
P.append(page(MOD + '<h2>BILAN, PLAN D’ACTION ET CERTIFICATION</h2>' + liste([
    ("Synthèse", "Synthèse de la formation et feuille de route personnelle pour la suite du parcours réseaux."),
    ("Évaluation finale", f"Évaluation finale, projet validé et certificat « {m['titre_en']} »."),
    ("Et après ?", fin.get(m["code"], "Orientation vers les parcours techniques spécialisés."))])))
serie = "".join(f'<div class="{"ici" if c == m["code"] else ""}"><b>{c}</b>CCNA {c[-1]}</div>' for c in ("T008A1", "T008A2", "T008A3")) if m["code"].startswith("T008") else ""
P.append(page(f'<h2>LA SÉRIE CCNA</h2><p class="chapo">Trois modules pour couvrir tout le CCNA, à suivre dans l’ordre ou à rejoindre selon votre niveau.</p><div class="serie">{serie}</div>'
              f'<p class="chapo" style="margin-top:44px">{m["prix_usd"]} $ par personne et par module · {m["heures"]} h sur {e(m["duree"])}, en ligne · 15 personnes au maximum.</p>'
              f'<p class="chapo">aiendlessbootcamp.github.io</p>', "SCANNEZ LE CODE QR POUR PLUS D’INFO", qr=True))

Path(a.sortie).write_text(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(P)}</body></html>', "utf-8")
print(a.sortie, len(P), "pages")
