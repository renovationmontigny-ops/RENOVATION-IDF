# Génère les pages HTML du site Rénovation IDF (python3 build.py)
import os, urllib.parse

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site-web')

NAME = 'Rénovation IDF'
TEL, TELF = '0770196176', '07 70 19 61 76'
FIXE, FIXEF = '0185110552', '01 85 11 05 52'
EMAIL = 'renovationmontigny@gmail.com'
ADDR = '71 rue Jacques Verniol, 95370 Montigny-lès-Cormeilles'
VILLE = 'Montigny-lès-Cormeilles'
WA = 'https://wa.me/33770196176?text=' + urllib.parse.quote('Bonjour, je vous envoie une photo pour un devis.')

def svg(d): return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I = dict(
  phone=svg('<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>'),
  cam=svg('<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>'),
  shield=svg('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'),
  award=svg('<circle cx="12" cy="8" r="6"/><path d="M15.48 12.89 17 22l-5-3-5 3 1.52-9.11"/>'),
  pin=svg('<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>'),
  house=svg('<path d="M3 9.5 12 3l9 6.5"/><path d="M5 8.5V21h14V8.5"/><path d="M10 21v-6h4v6"/>'),
  check=svg('<path d="M20 6 9 17l-5-5"/>'),
  arrow=svg('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>'),
  left=svg('<path d="m15 18-6-6 6-6"/>'),
  right=svg('<path d="m9 18 6-6-6-6"/>'),
  lock=svg('<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>'),
  clock=svg('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'),
)

REVIEWS = [
  'Nous avons fait appel à l’entreprise Rénovation IDF pour le nettoyage de notre toiture et nous sommes très satisfaits. Excellent travail et rendu magnifique, notre toiture est comme neuve. Personne très agréable et professionnelle. Je recommande vivement.',
  'Les travaux importants (réfection complète de toiture sur maison mitoyenne) réalisés par l’équipe de Rénovation IDF se sont bien déroulés, l’entreprise a été efficace et a bien travaillé.',
  'Entreprise très sérieuse, j’ai fait appel à leurs services pour rattraper le travail bâclé d’une autre société, ils ont été très réactifs, efficaces et extrêmement agréables. Prix abordable en plus. Pas d’hésitation, il faut foncer.',
]
def rev(i):
    return f'<blockquote class="rev"><span class="stars" aria-label="5 étoiles sur 5">★★★★★</span><p>« {REVIEWS[i]} »</p><cite>Avis Google · 5/5</cite></blockquote>'

SERVICES = [  # page, titre, image, résumé, option du formulaire
  ('couverture.html', 'Couverture et toiture', 'toiture-apres.jpg', 'Réparation, réfection complète, fenêtres de toit, démoussage et nettoyage.', 'Couverture / toiture'),
  ('zinguerie.html', 'Zinguerie', 'noue-apres.jpg', 'Gouttières, descentes, noues, chéneaux, abergements et rives.', 'Zinguerie / gouttières'),
  ('ravalement.html', 'Ravalement de façade', 'ravalement-apres.jpg', 'Nettoyage, reprise des fissures, enduit et peinture de façade.', 'Ravalement de façade'),
  ('peinture.html', 'Peinture', 'pignon-rives.jpg', 'Façades, pignons, boiseries, rives et volets, intérieur et extérieur.', 'Peinture'),
]
OPTIONS = [s[4] for s in SERVICES] + ['Démoussage / nettoyage de toiture', 'Autre']

CITIES = [('Montigny-lès-Cormeilles','95370','montigny-les-cormeilles'),('Herblay-sur-Seine','95220','herblay'),('Franconville','95130','franconville'),
          ('Cormeilles-en-Parisis','95240','cormeilles-en-parisis'),('Sannois','95110','sannois'),('Argenteuil','95100','argenteuil'),
          ('Taverny','95150','taverny'),('Cergy','95000','cergy'),('Sartrouville','78500','sartrouville')]
CITY_FILE = {v: f'couvreur-{slug}.html' for v, _, slug in CITIES}
VILLES = ['Montigny-lès-Cormeilles', 'Herblay-sur-Seine', 'Cormeilles-en-Parisis', 'Franconville', 'Sannois', 'Pierrelaye',
          'Beauchamp', 'Taverny', 'Ermont', 'Eaubonne', 'Argenteuil', 'Saint-Leu-la-Forêt', 'Conflans-Sainte-Honorine',
          'Saint-Ouen-l’Aumône', 'Pontoise', 'Cergy', 'Sartrouville', 'Houilles', 'Bezons', 'Maisons-Laffitte']

def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="images/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;family=Oswald:wght@500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/conversion.css">
</head>
<body>
<div class="top-strip">Déplacement et devis gratuits · Intervention dans un rayon de 30 km · Basés à {VILLE} (95)</div>
<header class="hdr"><div class="wrap">
<a href="index.html"><img class="logo" src="images/logo-renovation-idf.svg" alt="{NAME}, accueil" width="141" height="60"></a>
<nav class="nav" aria-label="Services"><a href="couverture.html">Couverture</a><a href="zinguerie.html">Zinguerie</a><a href="ravalement.html">Ravalement</a><a href="peinture.html">Peinture</a><a href="index.html#realisations">Réalisations</a></nav>
<div class="hdr-actions">
<a class="btn btn-blue" href="tel:{TEL}">{I['phone']}<span class="hide-mob">{TELF}</span><span class="hide-pc">Appeler</span></a>
<a class="btn btn-wa hide-m" href="{WA}">{I['cam']}WhatsApp</a>
</div></div></header>
<main>
'''

CITY_LINKS = ' · '.join(f'<a href="{f}">{v}</a>' for v, f in CITY_FILE.items())
FOOT = f'''</main>
<footer class="ftr"><div class="wrap">
<div class="cond">{NAME}</div>
<div>{ADDR}</div>
<div><a href="tel:{TEL}">{TELF}</a> · <a href="tel:{FIXE}">{FIXEF}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div class="ftr-cities">Couvreur à : {CITY_LINKS}</div>
<div><a href="confidentialite.html">Confidentialité</a><span> · </span><a href="#" data-cookie-settings>Gérer les cookies</a></div>
</div></footer>
<nav class="sticky" aria-label="Contact rapide">
<a class="btn btn-navy sq" href="tel:{TEL}" aria-label="Appeler le {TELF}">{I['phone']}</a>
<a class="btn btn-wa sq" href="{WA}" aria-label="Envoyer une photo sur WhatsApp">{I['cam']}</a>
<a class="btn btn-blue" href="#devis">Devis gratuit{I['arrow']}</a>
</nav>
<div class="cookie-banner" id="cookie-banner" role="dialog" aria-label="Cookies" hidden>
<p>Nous utilisons un cookie de mesure Facebook (pixel Meta) pour savoir combien de demandes de devis viennent de nos publicités. Il n'est déposé que si vous l'acceptez.</p>
<div class="cookie-actions"><button type="button" data-cookie-refuse>Refuser</button><button type="button" data-cookie-accept>Accepter</button></div>
</div>
<script src="js/conversion.js"></script>
</body>
</html>
'''

def call_buttons(cls):
    if cls == 'hide-mob':
        return f'<div class="btn-row hide-mob"><a class="btn btn-white" href="tel:{TEL}">{I["phone"]}{TELF}</a><a class="btn btn-wa" href="{WA}">{I["cam"]}Envoyer une photo sur WhatsApp</a></div>'
    return f'<div class="btn-row hide-pc"><a class="btn btn-white" href="tel:{TEL}">{I["phone"]}Appeler</a><a class="btn btn-wa" href="{WA}">{I["cam"]}WhatsApp</a></div>'

def lead_card(pfx, selected, title='Devis gratuit', cp='95370'):
    opts = ''.join(f'<option{" selected" if o == selected else ""}>{o}</option>' for o in OPTIONS)
    return f'''<div class="card" id="devis" data-lead-card>
<form novalidate>
<div style="display:flex;flex-direction:column;gap:12px">
<div class="card-hd"><span class="cond">{title}</span><small>30 secondes</small></div>
<div class="who"><img src="images/avatar.jpg" alt="" width="44" height="44"><div><b>Un artisan de l’équipe vous rappelle</b><br><span>Basés à {VILLE} · rayon de 30 km</span></div></div>
<label class="f">Vos travaux<select name="travaux">{opts}</select></label>
<div class="grid2"><label class="f">Prénom<input name="prenom" id="{pfx}-p" type="text" autocomplete="given-name" placeholder="Prénom" required></label><label class="f">Code postal<input name="code_postal" id="{pfx}-c" type="text" inputmode="numeric" autocomplete="postal-code" pattern="[0-9]{{5}}" maxlength="5" placeholder="{cp}" required></label></div>
<label class="f">Téléphone<input name="telephone" id="{pfx}-t" type="tel" autocomplete="tel" pattern="[0-9 .+()-]{{10,}}" placeholder="06 12 34 56 78" required></label>
<input class="sr" type="text" name="site_web" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="err" role="alert" hidden></div>
<button class="btn btn-blue btn-lg btn-block" type="submit">Recevoir mon devis gratuit</button>
<div class="fine">{I['shield']}Sans engagement · déplacement gratuit</div>
<p class="legal">En envoyant ce formulaire, vous acceptez d’être recontacté au sujet de votre projet. Vos données ne sont ni revendues ni transmises. <a href="confidentialite.html">Confidentialité</a>.</p>
</div></form>
<div class="done" hidden><div class="ok">{I['check']}</div><b>C’est envoyé&#160;!</b><p>On vous rappelle rapidement pour caler la visite. Pour une urgence (fuite, tuiles envolées), appelez directement le <a href="tel:{TEL}"><b style="font-size:inherit">{TELF}</b></a>.</p><button class="back" type="button" data-again>Refaire une demande</button></div>
</div>'''

def ba(a, b, la, lb, alt_a, alt_b, cap):
    return f'<figure class="ba"><div><div><img src="images/{a}" alt="{alt_a}" loading="lazy"><span>{la}</span></div><div><img src="images/{b}" alt="{alt_b}" loading="lazy"><span>{lb}</span></div></div><figcaption>{cap}</figcaption></figure>'

BA_TOIT = ba('toiture-pendant.jpg', 'toiture-apres.jpg', 'PENDANT', 'APRÈS', 'Toiture découverte, liteaux neufs posés', 'Même toiture recouverte de tuiles neuves', 'Réfection complète d’une toiture en tuiles')
BA_NOUE = ba('noue-avant.jpg', 'noue-apres.jpg', 'AVANT', 'APRÈS', 'Noue abîmée et tuiles encrassées, avant travaux', 'Noue refaite en zinc et tuiles neuves', 'Reprise d’une noue et des tuiles')
BA_RAV = ba('ravalement-pendant.jpg', 'ravalement-apres.jpg', 'PENDANT', 'APRÈS', 'Façade en cours de ravalement', 'Même façade ravalée et repeinte', 'Ravalement d’une façade sur rue')
BA_VELUX = ba('velux-pendant.jpg', 'velux-apres.jpg', 'PENDANT', 'APRÈS', 'Ouverture pour une fenêtre de toit', 'Fenêtre de toit posée et raccordée', 'Pose d’une fenêtre de toit')
BA_PEINT = ba('pignon-rives.jpg', 'rive-bois.jpg', 'PIGNON', 'RIVES', 'Pignon blanc repeint', 'Rives et bandeaux en bois', 'Peinture de pignon et de boiseries')

def tiles():
    t = ''.join(f'<a href="{p}"><img src="images/{img}" alt="" loading="lazy"><b>{t}</b><em>Devis gratuit →</em></a>' for p, t, img, _, _ in SERVICES)
    return f'''<section class="sec tint"><div class="wrap">
<span class="eyebrow">Tout ce qu’on fait</span><h2>Une seule entreprise pour votre toit et vos murs</h2>
<div class="tiles">{t}</div>
</div></section>
'''

WHY = f'''<div class="why"><div><span class="ic">{I['shield']}</span><div><b>Devis gratuit et détaillé</b><small>Poste par poste, sans engagement</small></div></div><div><span class="ic">{I['house']}</span><div><b>Toit et façade</b><small>Un seul interlocuteur pour toute la maison</small></div></div><div><span class="ic">{I['pin']}</span><div><b>Basés à {VILLE}</b><small>Intervention dans un rayon de 30 km</small></div></div></div>'''

def cta(title, text):
    return f'''<section class="sec" style="padding-top:0"><div class="cta-box"><div style="display:flex;flex-direction:column;gap:8px"><h2>{title}</h2><p style="color:#DCE6F7;font-size:16px;line-height:1.5">{text}</p></div>
<div class="btns" style="display:flex;flex-direction:column;gap:10px"><a class="btn btn-white btn-lg" href="#devis">Demander mon devis gratuit{I['arrow']}</a><a class="btn btn-blue btn-lg" href="tel:{TEL}">{I['phone']}{TELF}</a></div></div></section>
'''

def service_page(fname, title, desc, hero, h1a, h1b, lead, selected, chat_img, chat_msg, bas, review=2, badge='Rappel rapide', cp='95370'):
    html = head(title, desc)
    html += f'''
<section class="hero"><img src="images/{hero}" alt="" fetchpriority="high" style="opacity:.5"><div class="wrap">
<div class="hero-text">
<span class="badge blue">{I['clock']}{badge}</span>
<h1>{h1a}<br><span class="hl">{h1b}</span></h1>
<p class="lead">{lead}</p>
{call_buttons('hide-mob')}
</div>
{lead_card('a', selected, cp=cp)}
{call_buttons('hide-pc')}
</div></section>
''' + tiles() + f'''<section class="sec wa-sec"><div class="wrap split">
<div style="display:flex;flex-direction:column;gap:14px"><span class="eyebrow">Le plus simple</span><h2>Envoyez une photo de votre maison</h2>
<p>Toit, gouttière, façade ou boiseries : envoyez une photo sur WhatsApp. On regarde, on vous donne un premier avis et on cale la visite.</p>
<a class="btn btn-wa btn-lg hide-mob" href="{WA}" style="align-self:flex-start">{I['cam']}Envoyer ma photo sur WhatsApp</a></div>
<div style="display:flex;flex-direction:column;gap:14px"><div class="chat"><div class="me"><img src="images/{chat_img}" alt="Exemple de photo envoyée" loading="lazy"><span>{chat_msg}</span></div><div class="them">Bonjour, merci pour la photo. On regarde et on vous rappelle pour caler la visite.</div></div>
<a class="btn btn-wa btn-lg btn-block hide-pc" href="{WA}">{I['cam']}Envoyer ma photo sur WhatsApp</a></div>
</div></section>
<section class="sec"><div class="wrap split">
<div style="display:flex;flex-direction:column;gap:16px"><span class="eyebrow">Nos chantiers</span><h2>En images</h2>{"".join(bas)}</div>
<div style="display:flex;flex-direction:column;gap:16px"><span class="eyebrow">Pourquoi nous</span>
{WHY}
{rev(review)}
</div>
</div></section>
''' + cta('Un devis gratuit, sans engagement', 'On vient voir sur place et vous recevez un devis clair, poste par poste.') + FOOT
    open(os.path.join(OUT, fname), 'w').write(html)

# ---------------- Accueil ----------------
def index():
    svc = ''.join(f'<a href="{p}"><img src="images/{img}" alt="" loading="lazy"><span><strong>{t}</strong><small>{s}</small><em>Voir et demander un devis →</em></span></a>' for p, t, img, s, _ in SERVICES)
    gal_items = [('toiture-tuiles-rouges.jpg', 'Toiture en tuiles avec lucarnes'), ('chantier-echafaudage.jpg', 'Chantier de couverture sous échafaudage'),
                 ('toiture-pavillon.jpg', 'Couverture d’un pavillon'), ('facade-blanche.jpg', 'Façade et toiture rénovées'),
                 ('nettoyage-toiture.jpg', 'Nettoyage de toiture'), ('ravalement-echafaudage.jpg', 'Ravalement sous échafaudage'),
                 ('maison-tuiles.jpg', 'Toiture en tuiles mécaniques'), ('pignon-blanc.jpg', 'Pignon et rives rénovés')]
    gal = ''.join(f'<figure><img src="images/{f}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in gal_items)
    zone = ''.join(f'<a href="{CITY_FILE[v]}">{v}</a>' if v in CITY_FILE else f'<span>{v}</span>' for v in [c[0] for c in CITIES] + [x for x in VILLES if x not in ('Montigny-lès-Cormeilles','Herblay-sur-Seine','Franconville','Cormeilles-en-Parisis','Sannois','Argenteuil','Taverny','Cergy','Sartrouville')])
    html = head(f'{NAME} – Couvreur à {VILLE} | Toiture, Zinguerie, Ravalement, Peinture',
                f'{NAME}, à {VILLE} (95) : couverture, zinguerie, ravalement de façade et peinture dans un rayon de 30 km. Déplacement et devis gratuits.')
    html += f'''
<section class="hero"><img src="images/toiture-tuiles-rouges.jpg" alt="" fetchpriority="high"><div class="wrap">
<div class="hero-text">
<span class="badge">{I['pin']}{VILLE} · rayon de 30 km</span>
<span class="eyebrow">Couverture · Zinguerie · Ravalement · Peinture</span>
<h1>Votre couvreur dans le Val-d’Oise<br><span class="hl">Devis gratuit.</span></h1>
<p class="lead">Rénovation de toiture, zinguerie, ravalement de façade et peinture à {VILLE} et dans un rayon de 30 km.</p>
{call_buttons('hide-mob')}
</div>
{lead_card('h', OPTIONS[0], 'Votre devis gratuit')}
{call_buttons('hide-pc')}
</div></section>
<section class="sec tint"><div class="wrap">
<div class="center" style="display:flex;flex-direction:column;gap:8px"><span class="eyebrow">Nos services</span><h2>Quel est votre besoin&#160;?</h2></div>
<div class="svc">{svc}</div>
</div></section>
<section class="sec" style="padding-top:24px;padding-bottom:24px"><div class="wrap"><div class="trust">
<div><span class="ic">{I['shield']}</span><span>Devis<br class="hide-pc"> gratuit</span></div>
<div><span class="ic">{I['house']}</span><span>Toit<br class="hide-pc"> et façade</span></div>
<div><span class="ic">{I['pin']}</span><span>Rayon<br class="hide-pc"> de 30 km</span></div>
</div></div></section>
<section class="sec tint" id="realisations"><div class="wrap">
<div class="center" style="display:flex;flex-direction:column;gap:8px"><span class="eyebrow">Nos réalisations</span><h2>Le résultat parle pour nous</h2></div>
<div class="bas" style="display:flex;flex-direction:column;gap:20px">{BA_TOIT}{BA_RAV}{BA_NOUE}{BA_VELUX}</div>
<div class="gal">{gal}</div>
</div></section>
<section class="sec"><div class="wrap" style="display:flex;flex-direction:column;gap:20px">
<div class="center" style="display:flex;flex-direction:column;gap:8px"><span class="eyebrow">Avis clients</span><h2>Ils nous ont fait confiance</h2></div>
<div class="reviews">{rev(0)}{rev(1)}{rev(2)}</div>
</div></section>
<section class="sec tint"><div class="wrap">
<h2 class="center">Comment ça se passe</h2>
<div class="steps">
<div><span class="num">1</span><div><b>Vous décrivez votre besoin</b><small>30 secondes, sans engagement.</small></div></div>
<div><span class="num">2</span><div><b>On vous rappelle rapidement</b><small>Pour comprendre le problème et caler la visite.</small></div></div>
<div><span class="num">3</span><div><b>Visite et devis gratuits</b><small>Devis détaillé poste par poste.</small></div></div>
</div></div></section>
<section class="sec tint"><div class="wrap">
<span class="eyebrow">Zone d’intervention</span><h2>{VILLE} et 30 km autour</h2>
<div class="zone">{zone}</div>
</div></section>
<section class="sec"></section>
''' + cta('Un toit sain, une façade comme neuve', 'On vient voir sur place et vous recevez un devis clair, poste par poste.') + FOOT
    html = html.replace('<section class="sec"></section>\n', '')
    open(os.path.join(OUT, 'index.html'), 'w').write(html)

# ---------------- Questionnaire ----------------
def devis():
    jobs = [('Couverture / fuite', 'toiture-apres.jpg'), ('Zinguerie / gouttières', 'noue-apres.jpg'),
            ('Ravalement de façade', 'ravalement-apres.jpg'), ('Peinture', 'pignon-rives.jpg')]
    jb = ''.join(f'<button class="job" type="button" data-job="{j}"><img src="images/{im}" alt=""><span>{j}{I["right"]}</span></button>' for j, im in jobs)
    whens = [('Urgent', 'C’est urgent', 'fuite ou dégât en cours'), ('Bientôt', 'Dans les semaines à venir', 'à prévoir rapidement'), ('Comparaison', 'Je compare des devis', 'pas pressé')]
    wb = ''.join(f'<button class="when" type="button" data-when="{k}"><span><b>{b}</b><small>{s}</small></span>{I["right"]}</button>' for k, b, s in whens)
    chk = ''.join(f'<li>{I["check"]}{t}</li>' for t in ['Couverture, zinguerie, ravalement, peinture', 'Déplacement et devis gratuits, sans engagement', f'Basés à {VILLE}, rayon de 30 km'])
    html = head(f'Devis toiture et façade gratuit en 30 secondes | {NAME}',
                f'Un projet de toiture ou de façade ? Répondez à 3 questions et {NAME} vous rappelle rapidement. Déplacement et devis gratuits autour de {VILLE}.')
    html += f'''
<section class="hero-q"><img src="images/toiture-tuiles-rouges.jpg" alt="" fetchpriority="high"><div class="wrap">
<div class="hero-text">
<span class="badge">{I['pin']}{VILLE} · rayon de 30 km</span>
<span class="eyebrow" style="color:var(--sky)">Couverture · Façade · Val-d’Oise</span>
<h1>Un projet pour votre maison&#160;?<br><span class="hl">On vient voir.</span></h1>
<ul class="checks hide-mob">{chk}</ul>
<div class="btn-row hide-mob" style="display:flex;gap:12px"><a class="btn btn-white btn-lg" href="tel:{TEL}">{I['phone']}{TELF}</a><a class="btn btn-wa btn-lg" href="{WA}">{I['cam']}Envoyer une photo sur WhatsApp</a></div>
</div>
<div class="quiz-wrap" id="devis"><div class="card" data-quiz>
<div class="card-hd"><b style="font-size:17px">Votre devis gratuit</b><small data-step-label>Étape 1 sur 3</small></div>
<div class="bar"><i></i></div>
<div data-step="1" style="display:flex;flex-direction:column;gap:12px"><div class="q">Quels travaux&#160;?</div><div class="jobs">{jb}</div><div class="fine">Déplacement et devis gratuits · 30 secondes</div></div>
<div data-step="2" hidden style="display:flex;flex-direction:column;gap:10px"><div class="q">C’est pour quand&#160;?</div>{wb}<button class="back" type="button" data-back="1">{I['left']}Retour</button></div>
<div data-step="3" hidden><form novalidate style="display:flex;flex-direction:column;gap:10px"><div class="q">Où peut-on vous rappeler&#160;?</div>
<div class="grid2"><label class="f">Prénom<input name="prenom" id="q-p" type="text" autocomplete="given-name" placeholder="Prénom" required></label><label class="f">Code postal<input name="code_postal" id="q-c" type="text" inputmode="numeric" autocomplete="postal-code" pattern="[0-9]{{5}}" maxlength="5" placeholder="95370" required></label></div>
<label class="f">Téléphone<input name="telephone" id="q-t" type="tel" autocomplete="tel" pattern="[0-9 .+()-]{{10,}}" placeholder="06 12 34 56 78" required></label>
<input class="sr" type="text" name="site_web" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="err" role="alert" hidden></div>
<button class="btn btn-blue btn-lg btn-block" type="submit">Recevoir mon devis gratuit</button>
<div class="fine">{I['lock']}Votre numéro sert uniquement à vous rappeler</div>
<p class="legal">En envoyant ce formulaire, vous acceptez d’être recontacté au sujet de votre projet. Vos données ne sont ni revendues ni transmises. <a href="confidentialite.html">Confidentialité</a>.</p>
<button class="back" type="button" data-back="2">{I['left']}Retour</button></form></div>
<div data-step="4" hidden><div class="done"><div class="ok">{I['check']}</div><b>C’est envoyé&#160;!</b><p>On vous rappelle rapidement pour caler la visite. Pour une urgence (fuite, tuiles envolées), appelez directement le <a href="tel:{TEL}">{TELF}</a>.</p><button class="back" type="button" data-again>Refaire une demande</button></div></div>
</div></div>
</div></section>
<div class="quiz-row"><a class="btn btn-navy" href="tel:{TEL}">{I['phone']}Appeler</a><a class="btn btn-wa" href="{WA}">{I['cam']}Photo WhatsApp</a></div>
<section class="sec"><div class="wrap"><div class="trust">
<div><span class="ic">{I['shield']}</span><span>Devis<br class="hide-pc"> gratuit</span></div>
<div><span class="ic">{I['house']}</span><span>Toit<br class="hide-pc"> et façade</span></div>
<div><span class="ic">{I['pin']}</span><span>Rayon<br class="hide-pc"> de 30 km</span></div>
</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap split">
<div style="display:flex;flex-direction:column;gap:16px"><h2>Le résultat parle <em>pour nous</em></h2>{BA_TOIT}</div>
<div style="display:flex;flex-direction:column;gap:16px">{BA_RAV}<div class="reviews">{rev(1)}{rev(2)}</div></div>
</div></section>
<section class="sec tint"><div class="wrap">
<h2 class="center">Comment ça se passe</h2>
<div class="steps">
<div><span class="num">1</span><div><b>Vous répondez à 3 questions</b><small>30 secondes, sans engagement.</small></div></div>
<div><span class="num">2</span><div><b>On vous rappelle rapidement</b><small>Pour comprendre le problème et caler la visite.</small></div></div>
<div><span class="num">3</span><div><b>Visite et devis gratuits</b><small>Devis détaillé poste par poste.</small></div></div>
</div></div></section>
<section class="sec" ><div class="cta-box"><div style="display:flex;flex-direction:column;gap:8px"><h2>Un toit sain, une façade comme neuve</h2><p style="color:#DCE6F7;font-size:16px;line-height:1.5">Déplacement et devis gratuits, sans engagement.</p></div>
<div class="btns" style="display:flex;flex-direction:column;gap:10px"><a class="btn btn-white btn-lg" href="#devis">Demander mon devis gratuit{I['arrow']}</a><a class="btn btn-blue btn-lg" href="tel:{TEL}">{I['phone']}{TELF}</a></div></div></section>
''' + FOOT
    open(os.path.join(OUT, 'devis.html'), 'w').write(html)

index()
devis()
service_page('couverture.html', f'Couvreur à {VILLE} : réparation et rénovation de toiture | {NAME}',
    f'Fuite, tuiles cassées, toiture à refaire, fenêtre de toit, démoussage ? {NAME} intervient à {VILLE} et dans un rayon de 30 km. Devis gratuit.',
    'toiture-apres.jpg', 'Toiture à refaire&#160;?', 'On s’en occupe.',
    f'Réparation de fuite, réfection complète, fenêtres de toit, démoussage et nettoyage : {NAME} intervient autour de {VILLE}.',
    'Couverture / toiture', 'toiture-tuiles-chantier.jpg', 'Bonjour, des tuiles ont bougé et j’ai une fuite au plafond, vous pouvez passer&#160;?',
    [BA_TOIT, BA_VELUX], review=0)
service_page('zinguerie.html', f'Gouttières et zinguerie à {VILLE} | {NAME}',
    f'Gouttières, descentes, noues, chéneaux et abergements autour de {VILLE}. Déplacement et devis gratuits.',
    'noue-apres.jpg', 'Gouttière ou noue qui fuit&#160;?', 'On la refait.',
    'Gouttières, descentes, noues, chéneaux, abergements et habillage des rives : pose, remplacement et réparation.',
    'Zinguerie / gouttières', 'noue-avant.jpg', 'Bonjour, l’eau passe au niveau de la noue quand il pleut, vous pouvez regarder&#160;?',
    [BA_NOUE])
service_page('ravalement.html', f'Ravalement de façade à {VILLE} | {NAME}',
    f'Nettoyage, reprise des fissures, enduit et peinture de façade autour de {VILLE}. Déplacement et devis gratuits.',
    'ravalement-apres.jpg', 'Façade abîmée ou encrassée&#160;?', 'On la ravale.',
    'Nettoyage, reprise des fissures, enduit et peinture de façade, avec échafaudage quand il le faut.',
    'Ravalement de façade', 'ravalement-echafaudage.jpg', 'Bonjour, notre façade est fissurée et toute grise, vous pouvez nous faire un devis&#160;?',
    [BA_RAV])
service_page('peinture.html', f'Peinture intérieure et extérieure à {VILLE} | {NAME}',
    f'Peinture de façades, pignons, boiseries, rives et volets, intérieur et extérieur, autour de {VILLE}. Devis gratuit.',
    'pignon-blanc.jpg', 'Peinture à refaire&#160;?', 'On s’en charge.',
    'Façades, pignons, boiseries, rives et volets, mais aussi murs et plafonds : une peinture propre qui protège votre maison.',
    'Peinture', 'rive-bois.jpg', 'Bonjour, les boiseries du toit et le pignon sont à repeindre, vous pouvez passer&#160;?',
    [BA_PEINT])
print('ok')

for v, cp, slug in CITIES:
    service_page(CITY_FILE[v], f'Couvreur à {v} ({cp}) : toiture, devis gratuit | {NAME}',
        f'Couvreur à {v} : réparation de fuite, réfection de toiture, fenêtres de toit et démoussage. {NAME} vous rappelle rapidement. Déplacement et devis gratuits.',
        'toiture-apres.jpg', f'Couvreur à {v}', 'Devis gratuit.',
        f'Fuite, tuiles cassées, toiture à refaire, fenêtre de toit ou démoussage : {NAME} intervient à {v} et vous rappelle pour caler la visite.',
        'Couverture / toiture', 'toiture-tuiles-chantier.jpg', f'Bonjour, j’habite à {v}, j’ai une fuite au plafond depuis la pluie, vous pouvez passer&#160;?',
        [BA_TOIT, BA_VELUX], review=1, badge=f'{v} · {cp}', cp=cp)
print('villes ok')
