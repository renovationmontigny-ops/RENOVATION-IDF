# Rénovation IDF

Site web de Rénovation IDF : couverture, zinguerie, ravalement et peinture à Montigny-lès-Cormeilles (95) et dans un rayon de 30 km.

Le site est mis en ligne automatiquement avec GitHub Pages à chaque modification du dossier site-web (fichier .github/workflows/deploy.yml) : https://electis-wallonie.github.io/RENOVATION-IDF/

Organisation : le dossier site-web contient l'accueil (index.html), la page de devis en 3 questions (devis.html), les pages d'annonce (couverture.html, zinguerie.html, ravalement.html, peinture.html), les pages villes « Couvreur à … » (couvreur-*.html), la politique de confidentialité, les styles (css), le script des formulaires (js) et les photos de chantier (images). Les pages HTML sont générées par build.py : modifier ce fichier puis lancer `python3 build.py`.

## À compléter

- Formulaire de devis : créer une clé sur https://web3forms.com avec l'adresse renovationmontigny@gmail.com, puis la renseigner dans `WEB3FORMS_KEY` (site-web/js/conversion.js). Tant qu'elle est vide, le formulaire invite à appeler.
- Pixel Meta (facultatif) : renseigner `PIXEL_ID` dans site-web/js/conversion.js.
- Avis Google : 3 avis affichés ; ajouter la note et le nombre d'avis si besoin.
- SIRET et assurance décennale : à ajouter en pied de page et dans confidentialite.html une fois communiqués.
- Nom de domaine : ajouter un fichier CNAME à la racine si un domaine est utilisé.
