// ============================================================
// Rénovation IDF – formulaires de devis, questionnaire, pixel Meta
// ============================================================

// Envoi des demandes via Web3Forms (https://web3forms.com).
// Les demandes arrivent par email à l'adresse liée à cette clé.
const FORM_ENDPOINT = 'https://api.web3forms.com/submit';
const WEB3FORMS_KEY = ''; // À REMPLIR : clé Web3Forms liée à renovationmontigny@gmail.com

// Pixel Meta (facultatif). Vide = pas de pixel ni de bandeau cookies.
const PIXEL_ID = ''; // À REMPLIR : identifiant du pixel Meta de Rénovation IDF

const PHONE = '07 70 19 61 76';

// ---------- Provenance du visiteur (ajoutée à chaque demande) ----------
(() => {
  try {
    const p = new URLSearchParams(location.search);
    const src = p.get('utm_source') || (p.get('fbclid') ? 'facebook' : '') || (p.get('gclid') ? 'google' : '');
    if (src) {
      const camp = p.get('utm_campaign');
      sessionStorage.setItem('idf_source', src + (camp ? ' / ' + camp : ''));
    } else if (!sessionStorage.getItem('idf_source')) {
      let r = 'Direct';
      if (document.referrer && !document.referrer.includes(location.hostname)) {
        try { r = new URL(document.referrer).hostname; } catch (e) {}
      }
      sessionStorage.setItem('idf_source', r);
    }
  } catch (e) {}
})();
function rdSource() {
  try { return sessionStorage.getItem('idf_source') || 'Direct'; } catch (e) { return 'Inconnue'; }
}

// ---------- Pixel Meta, chargé seulement après accord ----------
let pixelLoaded = false;
function loadPixel() {
  if (pixelLoaded || !PIXEL_ID) return;
  pixelLoaded = true;
  !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
  n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
  n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
  t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
  document,'script','https://connect.facebook.net/en_US/fbevents.js');
  fbq('init', PIXEL_ID);
  fbq('track', 'PageView');
}
function rdLead() { if (pixelLoaded && window.fbq) fbq('track', 'Lead'); }

(() => {
  const KEY = 'idf_cookies';
  const banner = document.getElementById('cookie-banner');
  const get = () => { try { return localStorage.getItem(KEY); } catch (e) { return null; } };
  const set = v => { try { localStorage.setItem(KEY, v); } catch (e) {} };
  if (!PIXEL_ID || !banner) {
    document.querySelectorAll('[data-cookie-settings]').forEach(b => { const s = b.previousElementSibling; if (s) s.remove(); b.remove(); });
    return;
  }
  const c = get();
  if (c === 'accepte') loadPixel(); else if (c !== 'refuse') banner.hidden = false;
  banner.querySelector('[data-cookie-accept]').addEventListener('click', () => { set('accepte'); banner.hidden = true; loadPixel(); });
  banner.querySelector('[data-cookie-refuse]').addEventListener('click', () => { set('refuse'); banner.hidden = true; if (pixelLoaded) location.reload(); });
  document.querySelectorAll('[data-cookie-settings]').forEach(b => b.addEventListener('click', () => { banner.hidden = false; }));
})();

// ---------- Envoi d'une demande ----------
async function sendLead(fields) {
  const data = Object.assign({
    access_key: WEB3FORMS_KEY,
    subject: `Demande de devis – ${fields['Prénom']} (${fields['Code postal du chantier']}) – ${fields['Travaux']}`,
    from_name: 'Site Rénovation IDF',
    'Page': document.title,
    'Source': rdSource()
  }, fields);
  if (!WEB3FORMS_KEY) throw new Error('nokey');
  const res = await fetch(FORM_ENDPOINT, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
    body: JSON.stringify(data)
  });
  const json = await res.json().catch(() => ({}));
  if (!res.ok || json.success === false) throw new Error(json.message || ('HTTP ' + res.status));
  rdLead();
}

function validate(form) {
  let first = null;
  form.querySelectorAll('input[required]').forEach(i => {
    i.value = i.value.trim();
    const ok = i.checkValidity();
    i.setAttribute('aria-invalid', ok ? 'false' : 'true');
    if (!ok && !first) first = i;
  });
  form.querySelectorAll('input').forEach(i => i.addEventListener('input', () => i.removeAttribute('aria-invalid'), { once: true }));
  return first;
}
const MSG = {
  telephone: 'Vérifiez votre numéro de téléphone (ex : 06 12 34 56 78).',
  code_postal: 'Le code postal doit contenir 5 chiffres.'
};

function wireForm(form, getExtra, onDone) {
  const err = form.querySelector('.err');
  const btn = form.querySelector('button[type=submit]');
  form.addEventListener('submit', async e => {
    e.preventDefault();
    err.hidden = true;
    const bad = validate(form);
    if (bad) {
      err.textContent = bad.value ? (MSG[bad.name] || 'Merci de compléter ce champ.') : 'Merci de remplir tous les champs.';
      err.hidden = false; bad.focus(); return;
    }
    if (form.site_web && form.site_web.value) { onDone(); return; }
    const fields = Object.assign({
      'Travaux': form.travaux ? form.travaux.value : '',
      'Prénom': form.prenom.value,
      'Téléphone': form.telephone.value,
      'Code postal du chantier': form.code_postal.value
    }, getExtra ? getExtra() : {});
    const label = btn.textContent;
    btn.disabled = true; btn.textContent = 'Envoi…';
    try {
      await sendLead(fields);
      onDone();
    } catch (ex) {
      err.textContent = ex.message === 'nokey'
        ? `Le formulaire n'est pas encore activé. Appelez-nous au ${PHONE}.`
        : `L'envoi n'a pas fonctionné. Réessayez ou appelez-nous au ${PHONE}.`;
      err.hidden = false;
    } finally {
      btn.disabled = false; btn.textContent = label;
    }
  });
}

// Formulaires simples (accueil, pages d'annonce)
document.querySelectorAll('[data-lead-card]').forEach(card => {
  const form = card.querySelector('form');
  const done = card.querySelector('.done');
  wireForm(form, null, () => { form.hidden = true; done.hidden = false; });
  const again = card.querySelector('[data-again]');
  if (again) again.addEventListener('click', () => { form.reset(); done.hidden = true; form.hidden = false; });
});

// Questionnaire en 3 étapes
document.querySelectorAll('[data-quiz]').forEach(quiz => {
  const steps = quiz.querySelectorAll('[data-step]');
  const bar = quiz.querySelector('.bar i');
  const label = quiz.querySelector('[data-step-label]');
  const widths = { 1: '25%', 2: '55%', 3: '85%', 4: '100%' };
  const state = { job: '', when: '' };
  const show = n => {
    steps.forEach(s => { s.hidden = s.dataset.step !== String(n); });
    bar.style.width = widths[n];
    label.textContent = n === 4 ? 'Terminé' : `Étape ${n} sur 3`;
  };
  quiz.querySelectorAll('[data-job]').forEach(b => b.addEventListener('click', () => { state.job = b.dataset.job; show(2); }));
  quiz.querySelectorAll('[data-when]').forEach(b => b.addEventListener('click', () => { state.when = b.dataset.when; show(3); }));
  quiz.querySelectorAll('[data-back]').forEach(b => b.addEventListener('click', () => show(Number(b.dataset.back))));
  const form = quiz.querySelector('form');
  wireForm(form, () => ({ 'Travaux': state.job, 'Délai': state.when }), () => show(4));
  quiz.querySelector('[data-again]').addEventListener('click', () => { form.reset(); state.job = state.when = ''; show(1); });
  show(1);
});
