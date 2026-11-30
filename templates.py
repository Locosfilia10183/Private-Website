# -*- coding: utf-8 -*-
"""
Checker Platform — Templates v19.0
Fettes Upgrade: Neon, Glass, Particles, Glow, Animations
"""

LOGIN_HTML = """<!DOCTYPE html>
<html lang="de"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
<title>Checker Platform — Login</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#03050a;--card:#0a0f1c;--card2:#0f1730;--line:#1a2438;--line2:#26334f;
  --text:#f0f4ff;--muted:#7e8ea8;--acc:#5b8cff;--acc2:#a05cff;--acc3:#00e5ff;
  --ok:#2ee59d;--bad:#ff5c7a;--warn:#ffcc66;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:Inter,system-ui,sans-serif;background:var(--bg);color:var(--text);min-height:100vh;overflow:hidden}
/* ==== Animated Background ==== */
.bg-wrap{position:fixed;inset:0;z-index:0;overflow:hidden}
.bg-grid{position:absolute;inset:-2px;background-image:
  linear-gradient(rgba(91,140,255,.06) 1px,transparent 1px),
  linear-gradient(90deg,rgba(91,140,255,.06) 1px,transparent 1px);
  background-size:44px 44px;animation:gridmove 20s linear infinite}
@keyframes gridmove{0%{transform:translate(0,0)}100%{transform:translate(44px,44px)}}
.bg-glow{position:absolute;border-radius:50%;filter:blur(80px);opacity:.5;animation:float 12s ease-in-out infinite}
.bg-glow.g1{width:600px;height:600px;background:radial-gradient(circle,#5b8cff,transparent 70%);top:-200px;left:-150px}
.bg-glow.g2{width:500px;height:500px;background:radial-gradient(circle,#a05cff,transparent 70%);bottom:-180px;right:-140px;animation-delay:-4s}
.bg-glow.g3{width:400px;height:400px;background:radial-gradient(circle,#00e5ff,transparent 70%);top:50%;left:60%;animation-delay:-8s;opacity:.3}
@keyframes float{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(40px,-40px) scale(1.1)}}
/* Particles */
.particles{position:absolute;inset:0;overflow:hidden}
.particle{position:absolute;width:2px;height:2px;background:var(--acc);border-radius:50%;
  box-shadow:0 0 8px var(--acc),0 0 2px #fff;animation:rise linear infinite}
@keyframes rise{
  0%{transform:translateY(100vh) scale(0);opacity:0}
  10%{opacity:1}
  90%{opacity:1}
  100%{transform:translateY(-100vh) scale(1);opacity:0}
}
/* ==== Layout ==== */
.wrap{position:relative;z-index:2;min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px}
.card{width:100%;max-width:480px;background:linear-gradient(180deg,rgba(17,26,43,.85),rgba(8,12,24,.92));
border:1px solid rgba(91,140,255,.18);border-radius:26px;padding:36px 32px;backdrop-filter:blur(24px);
box-shadow:
  0 30px 80px rgba(0,0,0,.6),
  0 0 0 1px rgba(255,255,255,.03) inset,
  0 -1px 30px rgba(91,140,255,.15);
position:relative;overflow:hidden}
.card::before{content:"";position:absolute;top:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(91,140,255,.6),rgba(160,92,255,.6),transparent)}
.card::after{content:"";position:absolute;inset:-1px;border-radius:26px;pointer-events:none;
  background:radial-gradient(600px 200px at 50% 0%,rgba(91,140,255,.15),transparent 60%);
  opacity:.8}
/* ==== Brand ==== */
.brand{display:flex;align-items:center;gap:12px;margin-bottom:22px;position:relative;z-index:1}
.brand-logo{width:44px;height:44px;border-radius:13px;
  background:linear-gradient(135deg,#5b8cff,#a05cff 50%,#00e5ff);
  background-size:200% 200%;animation:logoShift 6s ease infinite;
  display:flex;align-items:center;justify-content:center;font-weight:900;font-size:19px;color:#fff;
  box-shadow:0 10px 30px rgba(91,140,255,.5),0 0 0 1px rgba(255,255,255,.1) inset}
@keyframes logoShift{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
.brand-text .name{font-size:12px;letter-spacing:.22em;text-transform:uppercase;
  background:linear-gradient(90deg,#8ab0ff,#b39dff,#4ad9ff);-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;background-clip:text;font-weight:800}
.brand-text .sub{font-size:10px;color:var(--muted);letter-spacing:.14em;text-transform:uppercase;font-weight:600;margin-top:2px}
/* ==== Typo ==== */
h1{margin:6px 0 8px;font-size:30px;font-weight:900;letter-spacing:-.03em;line-height:1.1;position:relative;z-index:1}
h1 .grad{background:linear-gradient(135deg,#fff 20%,#8ab0ff 60%,#b39dff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
p.sub{margin:0 0 22px;color:var(--muted);font-size:14px;line-height:1.6;position:relative;z-index:1}
p.sub b{color:#8ab0ff}
/* ==== Badge ==== */
.step-badge{display:inline-flex;align-items:center;gap:8px;font-size:10px;letter-spacing:.16em;
  text-transform:uppercase;color:#8ab0ff;font-weight:800;margin-bottom:14px;padding:6px 12px;border-radius:99px;
  background:rgba(91,140,255,.08);border:1px solid rgba(91,140,255,.25);position:relative;z-index:1}
.step-badge .n{width:20px;height:20px;border-radius:50%;background:linear-gradient(135deg,#5b8cff,#a05cff);
  display:flex;align-items:center;justify-content:center;font-size:10px;color:#fff;font-weight:800;
  box-shadow:0 0 12px rgba(91,140,255,.6)}
.step-badge.owner{color:#ffcc66;background:rgba(255,204,102,.08);border-color:rgba(255,204,102,.3)}
.step-badge.owner .n{background:linear-gradient(135deg,#ffcc66,#ff8c42);box-shadow:0 0 12px rgba(255,204,102,.6)}
/* ==== Input ==== */
label{display:block;font-size:11px;color:var(--muted);margin:0 0 8px;font-weight:700;
  text-transform:uppercase;letter-spacing:.1em;position:relative;z-index:1}
.input-wrap{position:relative;z-index:1;margin-bottom:18px}
.input-wrap::before{content:"";position:absolute;top:0;left:0;right:0;bottom:0;
  border-radius:14px;padding:1px;background:linear-gradient(135deg,rgba(91,140,255,.4),rgba(160,92,255,.4));
  -webkit-mask:linear-gradient(#fff 0 0) content-box,linear-gradient(#fff 0 0);
  -webkit-mask-composite:xor;mask-composite:exclude;opacity:0;transition:.3s;pointer-events:none}
.input-wrap:focus-within::before{opacity:1}
input{width:100%;padding:14px 16px;border-radius:13px;border:1px solid var(--line);
background:rgba(3,5,10,.75);color:var(--text);font-size:14px;font-family:inherit;
transition:.2s;position:relative;z-index:1}
input:focus{outline:none;border-color:transparent;background:rgba(3,5,10,.95);
box-shadow:0 0 0 4px rgba(91,140,255,.12),0 0 40px rgba(91,140,255,.15)}
input::placeholder{color:#3a4a68}
.code-input{font-size:30px;letter-spacing:.6em;text-align:center;font-weight:900;
  font-family:'JetBrains Mono',ui-monospace,monospace;padding:20px 16px}
/* ==== Button ==== */
button{width:100%;padding:15px;border:0;border-radius:13px;
background:linear-gradient(135deg,#4d7fff,#7a5cff);color:#fff;font-weight:900;font-size:14px;cursor:pointer;
transition:.2s;letter-spacing:.02em;box-shadow:0 10px 30px rgba(91,140,255,.4),
  0 0 0 1px rgba(255,255,255,.06) inset;font-family:inherit;position:relative;z-index:1;overflow:hidden}
button::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent,rgba(255,255,255,.3),transparent);
  transform:translateX(-100%);transition:.6s}
button:hover{filter:brightness(1.12);transform:translateY(-2px);box-shadow:0 14px 40px rgba(91,140,255,.55)}
button:hover::after{transform:translateX(100%)}
button.secondary{background:var(--card2);color:var(--text);border:1px solid var(--line);box-shadow:none}
button.secondary:hover{border-color:var(--acc)}
button.owner{background:linear-gradient(135deg,#1a2030,#0a0f1c);border:1px solid rgba(255,204,102,.4);
  box-shadow:0 10px 30px rgba(255,204,102,.2);color:#ffcc66}
button.owner:hover{box-shadow:0 14px 40px rgba(255,204,102,.35)}
/* ==== Error ==== */
.err{background:rgba(255,92,122,.1);border:1px solid rgba(255,92,122,.35);color:#ffb3c0;
padding:12px 14px;border-radius:12px;margin-bottom:18px;font-size:13px;font-weight:500;
display:flex;align-items:center;gap:10px;position:relative;z-index:1}
.err::before{content:"⚠";font-size:16px}
/* ==== Hint ==== */
.hint{margin-top:20px;font-size:12px;color:var(--muted);line-height:1.85;padding:16px;
background:linear-gradient(135deg,rgba(91,140,255,.05),rgba(160,92,255,.05));
border-radius:12px;border:1px solid rgba(91,140,255,.12);position:relative;z-index:1}
.hint b{color:#8ab0ff}
.hint code{background:rgba(91,140,255,.12);padding:2px 7px;border-radius:6px;color:#8ab0ff;
  font-family:'JetBrains Mono',monospace;font-size:11.5px}
/* ==== Bot CTA ==== */
.bot-cta-wrap{margin:0 0 16px;padding:16px;border-radius:14px;
  background:linear-gradient(135deg,rgba(91,140,255,.08),rgba(160,92,255,.08));
  border:1px solid rgba(91,140,255,.22);position:relative;z-index:1;overflow:hidden}
.bot-cta-wrap::before{content:"";position:absolute;top:0;left:0;bottom:0;width:3px;
  background:linear-gradient(180deg,#5b8cff,#a05cff);box-shadow:0 0 20px #5b8cff}
.bot-cta-title{font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;
  color:#8ab0ff;margin-bottom:10px;display:flex;align-items:center;gap:8px}
.bot-cta-title code{background:rgba(91,140,255,.18);padding:3px 9px;border-radius:7px;
  color:#b39dff;font-family:'JetBrains Mono',monospace;font-size:11px}
.bot-cta{display:block;padding:14px;border-radius:12px;text-decoration:none;transition:.2s;
  background:linear-gradient(135deg,rgba(91,140,255,.16),rgba(160,92,255,.16));
  border:1px solid rgba(91,140,255,.4);color:var(--text);position:relative;overflow:hidden}
.bot-cta:hover{transform:translateY(-2px);box-shadow:0 16px 40px rgba(91,140,255,.35);
  border-color:rgba(160,92,255,.6)}
.bot-cta-handle{display:block;font-weight:900;font-size:18px;color:#8ab0ff;
  margin-bottom:6px;letter-spacing:-.01em}
.bot-cta-sub{display:block;font-size:12px;line-height:1.65;color:var(--muted)}
.bot-cta-sub b{color:#b39dff;font-weight:800}
/* ==== Owner Mode ==== */
@keyframes ownerPulse{
  0%,100%{box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 1px rgba(255,204,102,.25),0 0 60px rgba(255,204,102,.15)}
  50%{box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 1px rgba(255,204,102,.55),0 0 90px rgba(255,204,102,.35)}
}
.card.owner-mode{animation:ownerPulse 3.5s ease-in-out infinite;border-color:rgba(255,204,102,.35)}
.card.owner-mode::before{background:linear-gradient(90deg,transparent,rgba(255,204,102,.7),transparent)}
.lock-icon{display:inline-block;font-size:22px;margin-right:8px;filter:drop-shadow(0 0 12px rgba(255,204,102,.7))}
@media(max-width:520px){
  .card{padding:28px 22px}
  h1{font-size:24px}
  .code-input{font-size:24px;letter-spacing:.4em}
}
</style></head><body>
<div class="bg-wrap">
  <div class="bg-grid"></div>
  <div class="bg-glow g1"></div>
  <div class="bg-glow g2"></div>
  <div class="bg-glow g3"></div>
  <div class="particles" id="particles"></div>
</div>
<div class="wrap"><div class="card {% if step == 'owner_pw' %}owner-mode{% endif %}">
  <div class="brand">
    <div class="brand-logo">C</div>
    <div class="brand-text">
      <div class="name">Checker Platform</div>
      <div class="sub">v19.0 · Secure Access</div>
    </div>
  </div>

  {% if step == 'id' %}
    <div class="step-badge"><span class="n">1</span> Anmeldung</div>
    <h1><span class="grad">Willkommen</span></h1>
    <p class="sub">Melde dich mit deiner <b>Telegram-ID</b> an. Du bekommst einen 6-stelligen Code per Telegram.</p>

    <div class="bot-cta-wrap">
      <div class="bot-cta-title">📱 Schritt 1 — Bot öffnen und <code>/start</code></div>
      <a class="bot-cta" href="https://t.me/{{ bot_username or 'LoginBotSite_bot' }}" target="_blank" rel="noopener">
        <span class="bot-cta-handle">@{{ bot_username or 'LoginBotSite_bot' }}</span>
        <span class="bot-cta-sub">Klick hier oder such den Namen in Telegram und schick <b>/start</b>.<br>Ohne <b>/start</b> kann dir der Bot keinen Code schicken.</span>
      </a>
    </div>

    <div class="bot-cta-wrap" style="background:linear-gradient(135deg,rgba(46,229,157,.08),rgba(91,140,255,.08));border-color:rgba(46,229,157,.22)">
      <div class="bot-cta-title" style="color:#2ee59d">🔑 Schritt 2 — Telegram-ID</div>
      <p style="margin:0;font-size:12px;line-height:1.65;color:var(--muted)">
        Deine ID findest du in Telegram unter <b style="color:#2ee59d">Einstellungen</b> — oder schreib <b style="color:#2ee59d">@userinfobot</b> an.
      </p>
    </div>

    {% if error %}<div class="err">{{ error }}</div>{% endif %}

    <form method="post" autocomplete="off">
      <input type="hidden" name="action" value="request">
      <label>Deine Telegram ID</label>
      <div class="input-wrap">
        <input name="tg_id" placeholder="z.B. 123456789" required inputmode="numeric" autofocus value="{{ tg_id }}">
      </div>
      <button type="submit">Code anfordern →</button>
    </form>

    <div class="hint">
      <b>Kein Code bekommen?</b><br>
      1. Hast du dem Bot <b>@{{ bot_username or 'LoginBotSite_bot' }}</b> schon <b>/start</b> geschickt?<br>
      2. Ist deine Telegram-ID richtig? (nicht der @username, sondern die Nummer)<br>
      3. Warte 60 Sekunden und versuch's nochmal.
    </div>

  {% elif step == 'owner_pw' %}
    <div class="step-badge owner"><span class="n">⚿</span> Owner-Access</div>
    <h1><span class="lock-icon">🔒</span><span class="grad">Owner Login</span></h1>
    <p class="sub">Diese ID ist geschützt. Gib das <b>Owner-Passwort</b> ein.</p>

    {% if error %}<div class="err">{{ error }}</div>{% endif %}

    <form method="post" autocomplete="off">
      <input type="hidden" name="action" value="owner_verify">
      <input type="hidden" name="tg_id" value="{{ tg_id }}">
      <label>Owner-Passwort</label>
      <div class="input-wrap">
        <input type="password" name="password" placeholder="••••••••••" required autofocus autocomplete="current-password">
      </div>
      <button type="submit" class="owner">⚿ Entsperren</button>
    </form>

    <form method="post" style="margin-top:12px" autocomplete="off">
      <input type="hidden" name="action" value="back">
      <button type="submit" class="secondary">← Zurück</button>
    </form>

  {% else %}
    <div class="step-badge"><span class="n">2</span> Schritt 2 von 2</div>
    <h1><span class="grad">Code eingeben</span></h1>
    <p class="sub">Wir haben einen 6-stelligen Code an die Telegram-ID <b>{{ tg_id }}</b> geschickt. Gültig für 5 Minuten.</p>

    {% if error %}<div class="err">{{ error }}</div>{% endif %}

    <form method="post" autocomplete="off">
      <input type="hidden" name="action" value="verify">
      <input type="hidden" name="tg_id" value="{{ tg_id }}">
      <label>6-stelliger Code</label>
      <div class="input-wrap">
        <input class="code-input" name="code" placeholder="------" required inputmode="numeric"
               maxlength="6" pattern="[0-9]{6}" autofocus autocomplete="one-time-code">
      </div>
      <button type="submit">Einloggen →</button>
    </form>

    <form method="post" style="margin-top:12px" autocomplete="off">
      <input type="hidden" name="action" value="request">
      <input type="hidden" name="tg_id" value="{{ tg_id }}">
      <button type="submit" class="secondary">↻ Neuen Code anfordern</button>
    </form>

    <div class="hint">
      Kein Code bekommen? <b>Warte 60s</b> und klick „Neuen Code anfordern".<br>
      Falls nichts ankommt, prüfe ob du dem Bot <b>@{{ bot_username or 'LoginBotSite_bot' }}</b> <b>/start</b> geschickt hast.
    </div>
  {% endif %}
</div></div>

<script>
async function loadApiKeys(){
  const r=await api('/api/v1/keys');
  if(!r.ok){$('apikeys_table').innerHTML='<tr><td colspan="7" class="empty">Fehler beim Laden</td></tr>';return;}
  const keys=r.keys||[];
  if(!keys.length){$('apikeys_table').innerHTML='<tr><td colspan="7" class="empty">Noch keine Keys</td></tr>';return;}
  $('apikeys_table').innerHTML=keys.map(k=>`<tr>
    <td class="mono">${esc(k.key_prefix)}…</td>
    <td>${esc(k.label||'—')}</td>
    <td>${k.rate_limit_per_min}/min</td>
    <td>${k.total_calls||0}</td>
    <td>${k.last_used?shortTime(k.last_used):'—'}</td>
    <td>${k.enabled?'<span class="badge b-ok">aktiv</span>':'<span class="badge b-bad">revoked</span>'}</td>
    <td>
      ${k.enabled?`<button class="btn btn-x btn-sm" onclick="revokeKey(${k.id})">revoke</button>`:''}
      <button class="btn btn-r btn-sm" onclick="deleteKey(${k.id})">✕</button>
    </td>
  </tr>`).join('');
}
async function createApiKey(){
  const label=$('new_key_label').value.trim();
  const rl=parseInt($('new_key_rl').value)||60;
  const r=await api('/api/v1/keys',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({label:label, rate_limit_per_min:rl})});
  if(!r.ok){toast(r.error||'Fehler','err');return;}
  $('new_key_label').value='';
  const k=r.key;
  $('new_key_box').style.display='';
  $('new_key_value').textContent=k.raw;
  toast('Key erstellt — jetzt kopieren!');
  loadApiKeys();
}
async function revokeKey(id){
  if(!confirm('Key deaktivieren?'))return;
  const r=await api('/api/v1/keys/'+id+'/revoke',{method:'POST'});
  if(r.ok){toast('Key deaktiviert');loadApiKeys();}
}
async function deleteKey(id){
  if(!confirm('Key wirklich löschen?'))return;
  const r=await api('/api/v1/keys/'+id,{method:'DELETE'});
  if(r.ok){toast('Key gelöscht');loadApiKeys();}
}
function copyNewKey(){
  const v=$('new_key_value').textContent;
  if(!v)return;
  navigator.clipboard.writeText(v);
  toast('Key kopiert');
}
function hideNewKey(){ $('new_key_box').style.display='none'; }

// Particles generieren
(function(){
  const c = document.getElementById('particles');
  for(let i=0;i<40;i++){
    const p = document.createElement('div');
    p.className = 'particle';
    p.style.left = Math.random()*100+'%';
    p.style.animationDuration = (8+Math.random()*10)+'s';
    p.style.animationDelay = (-Math.random()*15)+'s';
    p.style.opacity = 0.3+Math.random()*0.7;
    if(Math.random()>0.7){
      p.style.background = '#a05cff';
      p.style.boxShadow = '0 0 8px #a05cff';
    } else if(Math.random()>0.5){
      p.style.background = '#00e5ff';
      p.style.boxShadow = '0 0 8px #00e5ff';
    }
    c.appendChild(p);
  }
})();
</script>
</body></html>"""


# DASHBOARD_HTML wird in Teil 2 & 3 eingefügt

DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="de"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
<title>Checker Platform v19.0</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#03050a;--card:#0a0f1c;--card2:#0f1730;--card3:#131c33;
  --line:#1a2438;--line2:#26334f;--line3:#3a4a68;
  --text:#f0f4ff;--muted:#7e8ea8;--muted2:#5a6a88;
  --acc:#5b8cff;--acc2:#a05cff;--acc3:#00e5ff;
  --ok:#2ee59d;--bad:#ff5c7a;--warn:#ffcc66;
  --neon:0 0 20px rgba(91,140,255,.5);
  --neon2:0 0 20px rgba(160,92,255,.5);
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:Inter,system-ui,sans-serif;background:var(--bg);color:var(--text);overflow-x:hidden}

/* ============ BACKGROUND ============ */
.bg-wrap{position:fixed;inset:0;z-index:0;overflow:hidden;pointer-events:none}
.bg-grid{position:absolute;inset:-2px;background-image:
  linear-gradient(rgba(91,140,255,.04) 1px,transparent 1px),
  linear-gradient(90deg,rgba(91,140,255,.04) 1px,transparent 1px);
  background-size:50px 50px;animation:gridmove 30s linear infinite}
@keyframes gridmove{0%{transform:translate(0,0)}100%{transform:translate(50px,50px)}}
.bg-glow{position:absolute;border-radius:50%;filter:blur(100px);opacity:.35;animation:float 15s ease-in-out infinite}
.bg-glow.g1{width:700px;height:700px;background:radial-gradient(circle,#5b8cff,transparent 70%);top:-250px;left:-200px}
.bg-glow.g2{width:600px;height:600px;background:radial-gradient(circle,#a05cff,transparent 70%);bottom:-250px;right:-200px;animation-delay:-5s}
.bg-glow.g3{width:500px;height:500px;background:radial-gradient(circle,#00e5ff,transparent 70%);top:40%;left:50%;animation-delay:-10s;opacity:.2}
@keyframes float{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(50px,-50px) scale(1.15)}}
.particles{position:absolute;inset:0;overflow:hidden}
.particle{position:absolute;width:2px;height:2px;background:var(--acc);border-radius:50%;
  box-shadow:0 0 8px var(--acc);animation:rise linear infinite}
@keyframes rise{0%{transform:translateY(100vh) scale(0);opacity:0}10%{opacity:1}90%{opacity:1}100%{transform:translateY(-100vh) scale(1);opacity:0}}

/* ============ LAYOUT ============ */
.app{position:relative;z-index:1;display:flex;min-height:100vh}

/* ==== SIDEBAR ==== */
.sidebar{width:260px;background:linear-gradient(180deg,rgba(15,23,48,.95),rgba(5,8,18,.95));
border-right:1px solid var(--line);padding:20px 14px;display:flex;flex-direction:column;gap:6px;
backdrop-filter:blur(20px);position:sticky;top:0;height:100vh;overflow-y:auto;flex-shrink:0;
box-shadow:4px 0 40px rgba(0,0,0,.4)}
.sb-brand{display:flex;align-items:center;gap:12px;padding:6px 8px 20px;border-bottom:1px solid var(--line);margin-bottom:14px;position:relative}
.sb-brand::after{content:"";position:absolute;bottom:-1px;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(91,140,255,.6),rgba(160,92,255,.6),transparent)}
.sb-logo{width:42px;height:42px;border-radius:12px;
  background:linear-gradient(135deg,#5b8cff,#a05cff 50%,#00e5ff);background-size:200% 200%;
  animation:logoShift 6s ease infinite;
  display:flex;align-items:center;justify-content:center;font-weight:900;font-size:19px;color:#fff;
  box-shadow:0 10px 30px rgba(91,140,255,.5),0 0 0 1px rgba(255,255,255,.1) inset;flex-shrink:0}
@keyframes logoShift{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
.sb-text .name{font-weight:900;font-size:15px;letter-spacing:-.02em}
.sb-text .sub{font-size:10px;color:var(--muted);letter-spacing:.14em;text-transform:uppercase;font-weight:700;margin-top:2px;
  background:linear-gradient(90deg,#8ab0ff,#b39dff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}

.nav-group{margin-top:10px}
.nav-label{font-size:9px;color:var(--muted2);letter-spacing:.18em;text-transform:uppercase;
font-weight:800;padding:12px 12px 8px;display:flex;align-items:center;gap:6px}
.nav-label::before{content:"";width:3px;height:3px;border-radius:50%;background:var(--acc);box-shadow:0 0 6px var(--acc)}
.nav-item{display:flex;align-items:center;gap:11px;padding:11px 13px;border-radius:11px;
font-size:13px;color:var(--muted);cursor:pointer;transition:.15s;font-weight:600;user-select:none;position:relative;overflow:hidden}
.nav-item::before{content:"";position:absolute;left:0;top:50%;transform:translateY(-50%);
  width:0;height:60%;background:linear-gradient(90deg,var(--acc),transparent);border-radius:0 4px 4px 0;
  transition:.2s;opacity:0}
.nav-item:hover{background:rgba(91,140,255,.06);color:var(--text)}
.nav-item:hover::before{width:3px;opacity:1}
.nav-item.active{background:linear-gradient(90deg,rgba(91,140,255,.15),rgba(160,92,255,.06));
color:var(--text);font-weight:800;box-shadow:0 0 0 1px rgba(91,140,255,.15) inset}
.nav-item.active::before{width:3px;opacity:1;height:80%}
.nav-item .ic{width:20px;text-align:center;font-size:15px;opacity:.9}
.nav-item.active .ic{filter:drop-shadow(0 0 8px var(--acc))}
.nav-item .badge{margin-left:auto;background:linear-gradient(135deg,#ff5c7a,#ff8c42);color:#fff;
font-size:10px;padding:2px 8px;border-radius:99px;font-weight:800;min-width:22px;text-align:center;
box-shadow:0 0 10px rgba(255,92,122,.5)}
.nav-item .badge.ok{background:linear-gradient(135deg,#2ee59d,#5b8cff);box-shadow:0 0 10px rgba(46,229,157,.5)}

.sb-footer{margin-top:auto;padding-top:14px;border-top:1px solid var(--line)}
.user-chip{display:flex;align-items:center;gap:11px;padding:11px;background:linear-gradient(135deg,rgba(91,140,255,.08),rgba(160,92,255,.08));
border:1px solid rgba(91,140,255,.2);border-radius:13px;font-size:12px;position:relative;overflow:hidden}
.user-chip::before{content:"";position:absolute;top:0;left:0;bottom:0;width:3px;
  background:linear-gradient(180deg,#5b8cff,#a05cff)}
.avatar{width:36px;height:36px;border-radius:11px;
  background:linear-gradient(135deg,#5b8cff,#a05cff);display:flex;align-items:center;justify-content:center;
  font-weight:900;color:#fff;font-size:14px;flex-shrink:0;box-shadow:0 6px 20px rgba(91,140,255,.4)}
.user-chip .name{font-weight:800;font-size:13px;letter-spacing:-.01em}
.user-chip .role{font-size:10px;color:var(--muted);text-transform:uppercase;letter-spacing:.1em;font-weight:700;margin-top:2px}

/* ==== MAIN ==== */
.main{flex:1;min-width:0;display:flex;flex-direction:column;position:relative;z-index:1}
.topbar{padding:18px 26px;display:flex;align-items:center;justify-content:space-between;gap:14px;
border-bottom:1px solid var(--line);background:rgba(3,5,10,.7);backdrop-filter:blur(20px);
position:sticky;top:0;z-index:20;flex-wrap:wrap}
.topbar h2{font-size:20px;font-weight:900;letter-spacing:-.02em;
  background:linear-gradient(135deg,#fff,#8ab0ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.topbar .sub{font-size:12px;color:var(--muted);margin-top:3px;font-weight:500}
.pillrow{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.pill{font-size:11px;color:var(--muted);background:var(--card2);border:1px solid var(--line);
padding:8px 14px;border-radius:99px;display:flex;align-items:center;gap:7px;font-weight:700;
transition:.2s;letter-spacing:.02em}
.pill:hover{border-color:var(--line2);transform:translateY(-1px)}
.pill b{color:var(--text);font-weight:800}
.pill .dot{width:8px;height:8px;border-radius:50%;background:var(--ok);box-shadow:0 0 10px var(--ok);animation:pulse 1.6s infinite}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.5;transform:scale(1.3)}}
.pill.acc{background:linear-gradient(135deg,rgba(91,140,255,.15),rgba(160,92,255,.1));border-color:rgba(91,140,255,.35);color:#8ab0ff}
.pill.bot{background:rgba(46,229,157,.1);border-color:rgba(46,229,157,.35);color:var(--ok)}
.pill.bot.off{background:rgba(255,204,102,.1);border-color:rgba(255,204,102,.35);color:var(--warn)}
.pill.proxy{background:rgba(160,92,255,.12);border-color:rgba(160,92,255,.35);color:#b39dff}
.pill.proxy.off{background:rgba(126,142,168,.08);border-color:var(--line);color:var(--muted)}
.pill.sub{background:rgba(46,229,157,.15);border-color:rgba(46,229,157,.45);color:var(--ok);box-shadow:0 0 20px rgba(46,229,157,.2)}

.content{padding:26px;flex:1;overflow-x:hidden}
.burger{display:none;background:var(--card2);border:1px solid var(--line);border-radius:11px;
padding:10px 14px;color:var(--text);cursor:pointer;font-size:17px}
@media(max-width:900px){
  .sidebar{position:fixed;left:0;top:0;z-index:100;transform:translateX(-100%);transition:.3s;box-shadow:20px 0 60px rgba(0,0,0,.6)}
  .sidebar.open{transform:translateX(0)}
  .burger{display:block}
  .content{padding:16px}
  .topbar{padding:14px 16px}
}

/* ==== STATS GRID ==== */
.grid{display:grid;gap:16px;margin-bottom:22px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.stat{background:linear-gradient(180deg,rgba(15,23,48,.9),rgba(10,15,28,.9));
border:1px solid var(--line);border-radius:18px;padding:22px;position:relative;overflow:hidden;
transition:.3s cubic-bezier(.2,.8,.2,1);cursor:default}
.stat::before{content:"";position:absolute;top:0;left:0;right:0;height:2px;
background:linear-gradient(90deg,var(--acc),var(--acc2),var(--acc3));background-size:200% 100%;
animation:shine 3s linear infinite}
@keyframes shine{0%{background-position:0% 0%}100%{background-position:200% 0%}}
.stat::after{content:"";position:absolute;top:-40px;right:-40px;width:120px;height:120px;border-radius:50%;
  background:radial-gradient(circle,rgba(91,140,255,.15),transparent 70%);filter:blur(20px);pointer-events:none}
.stat:hover{border-color:var(--line2);transform:translateY(-3px);box-shadow:0 20px 50px rgba(0,0,0,.5),0 0 30px rgba(91,140,255,.15)}
.stat.green::before{background:linear-gradient(90deg,var(--ok),var(--acc3),var(--ok));background-size:200% 100%}
.stat.red::before{background:linear-gradient(90deg,var(--bad),var(--warn),var(--bad));background-size:200% 100%}
.stat.purple::before{background:linear-gradient(90deg,var(--acc2),var(--acc3),var(--acc2));background-size:200% 100%}
.stat .v{font-size:30px;font-weight:900;letter-spacing:-.03em;line-height:1;
  background:linear-gradient(135deg,#fff,#8ab0ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.stat.green .v{background:linear-gradient(135deg,#fff,#2ee59d);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.stat.red .v{background:linear-gradient(135deg,#fff,#ff5c7a);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.stat.purple .v{background:linear-gradient(135deg,#fff,#b39dff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.stat .l{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.14em;margin-top:8px;font-weight:800}
.stat .ic-bg{position:absolute;top:16px;right:16px;font-size:26px;opacity:.15}

/* ==== CARD ==== */
.card{background:linear-gradient(180deg,rgba(15,23,48,.85),rgba(8,12,24,.9));
border:1px solid var(--line);border-radius:20px;padding:24px;margin-bottom:20px;position:relative;
backdrop-filter:blur(14px);transition:.2s;overflow:hidden}
.card:hover{border-color:var(--line2)}
.card h3{font-size:16px;font-weight:900;margin-bottom:18px;display:flex;align-items:center;gap:10px;letter-spacing:-.01em}
.card h3::before{content:"";width:4px;height:16px;border-radius:2px;
  background:linear-gradient(180deg,var(--acc),var(--acc2));box-shadow:0 0 12px var(--acc)}
.card h3 .hint{font-size:11px;color:var(--muted);font-weight:600;margin-left:auto;background:var(--card2);
  padding:4px 10px;border-radius:99px;border:1px solid var(--line)}

/* ==== INPUTS / BUTTONS ==== */
.row{display:flex;flex-wrap:wrap;gap:11px;align-items:center}
input,select,textarea{font-family:inherit;padding:12px 14px;border-radius:12px;border:1px solid var(--line);
background:rgba(3,5,10,.7);color:var(--text);font-size:13px;transition:.2s;position:relative}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--acc);
box-shadow:0 0 0 4px rgba(91,140,255,.12),0 0 30px rgba(91,140,255,.15)}
input::placeholder{color:var(--muted2)}
select option{background:#0f1730}
select optgroup{background:#03050a;color:#8ab0ff;font-weight:900;font-size:11px;
  text-transform:uppercase;letter-spacing:.14em;padding:8px 4px}
textarea{resize:vertical;min-height:90px;font-family:'JetBrains Mono',ui-monospace,monospace;font-size:12px;line-height:1.6}

.btn{padding:12px 18px;border:0;border-radius:12px;font-weight:800;font-size:13px;cursor:pointer;
transition:.2s;font-family:inherit;white-space:nowrap;position:relative;overflow:hidden;letter-spacing:.02em}
.btn::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent,rgba(255,255,255,.25),transparent);
  transform:translateX(-100%);transition:.5s}
.btn:hover::after{transform:translateX(100%)}
.btn-p{background:linear-gradient(135deg,#4d7fff,#7a5cff);color:#fff;
  box-shadow:0 8px 24px rgba(91,140,255,.35),0 0 0 1px rgba(255,255,255,.05) inset}
.btn-p:hover{filter:brightness(1.15);transform:translateY(-2px);box-shadow:0 12px 32px rgba(91,140,255,.5)}
.btn-g{background:rgba(46,229,157,.12);color:var(--ok);border:1px solid rgba(46,229,157,.4)}
.btn-g:hover{background:rgba(46,229,157,.2);box-shadow:0 0 20px rgba(46,229,157,.3)}
.btn-r{background:rgba(255,92,122,.12);color:var(--bad);border:1px solid rgba(255,92,122,.4)}
.btn-r:hover{background:rgba(255,92,122,.2);box-shadow:0 0 20px rgba(255,92,122,.3)}
.btn-x{background:var(--card2);color:var(--text);border:1px solid var(--line)}
.btn-x:hover{border-color:var(--line2);background:var(--card3)}
.btn-ltc{background:linear-gradient(135deg,#345d9d,#3d7bd1);color:#fff;box-shadow:0 8px 24px rgba(61,123,209,.35)}
.btn-ltc:hover{filter:brightness(1.15);transform:translateY(-2px)}
.btn-sm{padding:8px 12px;font-size:12px;border-radius:10px}

/* ==== TABLE ==== */
.tbl-wrap{overflow-x:auto;border-radius:14px;border:1px solid var(--line);
  background:rgba(3,5,10,.5);box-shadow:0 0 30px rgba(0,0,0,.3) inset}
table{width:100%;border-collapse:collapse;font-size:12.5px;min-width:600px}
th,td{padding:13px 15px;text-align:left;border-bottom:1px solid var(--line)}
th{color:var(--muted);font-size:10px;text-transform:uppercase;letter-spacing:.14em;font-weight:900;
background:rgba(10,15,28,.7);position:sticky;top:0;backdrop-filter:blur(10px)}
tr:last-child td{border-bottom:0}
tr:hover td{background:rgba(91,140,255,.05)}
td.mono{font-family:'JetBrains Mono',ui-monospace,monospace;font-size:12px}

/* ==== BADGES ==== */
.badge{display:inline-flex;align-items:center;gap:5px;padding:4px 11px;border-radius:99px;
font-size:10.5px;font-weight:900;letter-spacing:.03em}
.b-owner{background:rgba(255,204,102,.15);color:var(--warn);border:1px solid rgba(255,204,102,.35)}
.b-admin{background:rgba(160,92,255,.15);color:#b39dff;border:1px solid rgba(160,92,255,.35)}
.b-user{background:rgba(91,140,255,.12);color:var(--acc);border:1px solid rgba(91,140,255,.3)}
.b-ok{background:rgba(46,229,157,.12);color:var(--ok);border:1px solid rgba(46,229,157,.35)}
.b-bad{background:rgba(255,92,122,.12);color:var(--bad);border:1px solid rgba(255,92,122,.35)}
.b-warn{background:rgba(255,204,102,.12);color:var(--warn);border:1px solid rgba(255,204,102,.35)}
.b-online{background:rgba(46,229,157,.15);color:var(--ok);border:1px solid rgba(46,229,157,.35);
  box-shadow:0 0 12px rgba(46,229,157,.25)}
.b-offline{background:rgba(126,142,168,.08);color:var(--muted);border:1px solid var(--line)}
.b-run{background:rgba(91,140,255,.15);color:var(--acc);border:1px solid rgba(91,140,255,.35);
  box-shadow:0 0 12px rgba(91,140,255,.25)}
.b-done{background:rgba(46,229,157,.15);color:var(--ok);border:1px solid rgba(46,229,157,.35)}
.b-stop{background:rgba(255,204,102,.15);color:var(--warn);border:1px solid rgba(255,204,102,.35)}
.b-alive{background:rgba(46,229,157,.18);color:var(--ok);border:1px solid rgba(46,229,157,.45);
  box-shadow:0 0 15px rgba(46,229,157,.3)}
.b-dead{background:rgba(255,92,122,.15);color:var(--bad);border:1px solid rgba(255,92,122,.4)}

/* ==== MODE BADGES ==== */
.mode-badge{display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:99px;
font-size:10.5px;font-weight:900;letter-spacing:.03em;white-space:nowrap}
.m-payback{background:rgba(91,140,255,.15);color:#8ab0ff;border:1px solid rgba(91,140,255,.35)}
.m-lieferando{background:rgba(255,140,66,.15);color:#ffa860;border:1px solid rgba(255,140,66,.35)}
.m-rewe{background:rgba(46,229,157,.15);color:var(--ok);border:1px solid rgba(46,229,157,.35)}
.m-zalando{background:rgba(255,204,102,.15);color:var(--warn);border:1px solid rgba(255,204,102,.35)}
.m-zalando_lounge{background:rgba(255,204,102,.18);color:#ffd980;border:1px solid rgba(255,204,102,.5)}
.m-wolt{background:rgba(0,201,255,.15);color:#4ad9ff;border:1px solid rgba(0,201,255,.35)}
.m-amazon{background:rgba(255,153,0,.15);color:#ff9900;border:1px solid rgba(255,153,0,.4)}
.m-otto{background:rgba(219,0,0,.15);color:#ff6b6b;border:1px solid rgba(219,0,0,.4)}
.m-paypal{background:rgba(0,112,186,.15);color:#4aa8e0;border:1px solid rgba(0,112,186,.4)}
.m-netflix{background:rgba(229,9,20,.15);color:#ff5566;border:1px solid rgba(229,9,20,.4)}
.m-douglas{background:rgba(200,120,200,.15);color:#e08ae0;border:1px solid rgba(200,120,200,.4)}
.m-psn{background:rgba(0,70,180,.15);color:#5b8cff;border:1px solid rgba(0,70,180,.45)}
.m-emmy{background:rgba(210,45,35,.15);color:#ff6b60;border:1px solid rgba(210,45,35,.45)}
.m-uber{background:rgba(40,40,40,.4);color:#e0e0e0;border:1px solid rgba(180,180,180,.4)}
.m-picnic{background:rgba(230,30,60,.15);color:#ff5566;border:1px solid rgba(230,30,60,.4)}
.m-flaschenpost{background:rgba(0,90,180,.15);color:#4aa8e0;border:1px solid rgba(0,90,180,.4)}
.m-thalia{background:rgba(230,120,0,.15);color:#ff9900;border:1px solid rgba(230,120,0,.4)}
.m-lotto24{background:rgba(160,200,0,.15);color:#c8e050;border:1px solid rgba(160,200,0,.4)}
.m-temu{background:rgba(255,102,0,.15);color:#ff8c42;border:1px solid rgba(255,102,0,.4)}
.m-airbnb{background:rgba(255,90,95,.15);color:#ff5a5f;border:1px solid rgba(255,90,95,.4)}
.m-eventim{background:rgba(220,30,50,.15);color:#ff5566;border:1px solid rgba(220,30,50,.4)}
.m-tiktok_shop{background:rgba(0,0,0,.5);color:#fff;border:1px solid rgba(100,100,100,.5)}
.m-shein{background:rgba(0,0,0,.5);color:#fff;border:1px solid rgba(100,100,100,.5)}
.m-mcdonalds{background:rgba(255,200,0,.15);color:#ffd700;border:1px solid rgba(255,200,0,.4)}
.m-aliexpress{background:rgba(255,70,0,.15);color:#ff8c42;border:1px solid rgba(255,70,0,.4)}
.m-snapchat{background:rgba(255,252,0,.18);color:#fff940;border:1px solid rgba(255,252,0,.5)}
.m-fashionette{background:rgba(230,120,180,.15);color:#ff8cc8;border:1px solid rgba(230,120,180,.4)}
.m-garena{background:rgba(0,150,255,.15);color:#4ad9ff;border:1px solid rgba(0,150,255,.4)}
.m-pubg{background:rgba(255,150,0,.15);color:#ffa860;border:1px solid rgba(255,150,0,.4)}
.m-lime{background:rgba(0,255,120,.15);color:#2ee59d;border:1px solid rgba(0,255,120,.4)}
.m-check24{background:rgba(0,120,255,.15);color:#5b8cff;border:1px solid rgba(0,120,255,.4)}
.m-sixt{background:rgba(255,120,0,.15);color:#ff9900;border:1px solid rgba(255,120,0,.4)}
.m-miles{background:rgba(200,90,255,.15);color:#c084fc;border:1px solid rgba(200,90,255,.4)}
.m-freenow{background:rgba(255,80,150,.15);color:#ff6bad;border:1px solid rgba(255,80,150,.4)}
.m-takeaway{background:rgba(255,120,0,.15);color:#ffa860;border:1px solid rgba(255,120,0,.4)}
.m-deliveroo{background:rgba(0,200,180,.15);color:#4ad9d9;border:1px solid rgba(0,200,180,.4)}
.m-cooltra{background:rgba(0,200,120,.15);color:#4ad9a0;border:1px solid rgba(0,200,120,.4)}
.m-booking{background:rgba(0,60,180,.15);color:#5b8cff;border:1px solid rgba(0,60,180,.4)}
.m-bahnbonus{background:rgba(200,0,50,.15);color:#ff5566;border:1px solid rgba(200,0,50,.4)}
.m-hm{background:rgba(255,60,120,.15);color:#ff6b9d;border:1px solid rgba(255,60,120,.4)}
.m-lidl{background:rgba(0,60,180,.15);color:#4a8cff;border:1px solid rgba(0,60,180,.4)}
.m-peek_cloppenburg{background:rgba(230,0,90,.15);color:#ff5c8a;border:1px solid rgba(230,0,90,.4)}

/* ==== PROGRESS CARD ==== */
.progress-card-wrap{perspective:1600px;margin-bottom:20px}
.progress-card{position:relative;transform-style:preserve-3d;transition:transform 1.2s cubic-bezier(.2,.8,.2,1);border-radius:22px}
.progress-card.flipping{animation:flip3d 1.2s cubic-bezier(.2,.8,.2,1)}
@keyframes flip3d{0%{transform:rotateY(0deg)}50%{transform:rotateY(180deg)}100%{transform:rotateY(360deg)}}
.progress-inner{
  background:
    radial-gradient(700px 300px at 0% 0%,rgba(91,140,255,.15),transparent 60%),
    radial-gradient(700px 300px at 100% 100%,rgba(160,92,255,.18),transparent 60%),
    linear-gradient(180deg,rgba(15,23,48,.95),rgba(8,12,24,.95));
  border:1px solid rgba(91,140,255,.25);border-radius:22px;padding:26px;
  box-shadow:0 30px 80px rgba(0,0,0,.6),inset 0 1px 0 rgba(255,255,255,.05);
  position:relative;overflow:hidden}
.progress-inner::before{content:"";position:absolute;top:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(91,140,255,.7),rgba(160,92,255,.7),transparent)}
.progress-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px;flex-wrap:wrap;gap:10px}
.progress-head h3{margin:0;font-size:17px;font-weight:900}
.progress-glow{font-size:11px;color:#8ab0ff;letter-spacing:.16em;text-transform:uppercase;font-weight:900;
padding:6px 14px;border-radius:99px;background:rgba(91,140,255,.12);border:1px solid rgba(91,140,255,.35);
box-shadow:0 0 20px rgba(91,140,255,.25)}
.progress-glow.stopped{color:var(--warn);background:rgba(255,204,102,.12);border-color:rgba(255,204,102,.4);box-shadow:0 0 20px rgba(255,204,102,.3)}
.progress-glow.done{color:var(--ok);background:rgba(46,229,157,.12);border-color:rgba(46,229,157,.4);box-shadow:0 0 20px rgba(46,229,157,.3)}
.progress-bar-3d{height:16px;background:rgba(3,5,10,.8);border-radius:99px;overflow:hidden;
border:1px solid var(--line);position:relative;box-shadow:inset 0 2px 10px rgba(0,0,0,.5)}
.progress-bar-3d>i{display:block;height:100%;
background:linear-gradient(90deg,#2ee59d,#5b8cff,#a05cff,#00e5ff);
background-size:300% 100%;animation:shine 3s linear infinite;
transition:width .6s cubic-bezier(.2,.8,.2,1);box-shadow:0 0 25px rgba(91,140,255,.8)}
.progress-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:14px;margin-top:18px;position:relative;z-index:1}
.pstat{text-align:center;padding:14px 10px;border-radius:14px;background:rgba(3,5,10,.4);
border:1px solid var(--line);transition:.2s;position:relative;overflow:hidden}
.pstat::before{content:"";position:absolute;top:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(91,140,255,.3),transparent)}
.pstat:hover{border-color:var(--line2);transform:translateY(-2px)}
.pstat .n{font-size:22px;font-weight:900;letter-spacing:-.02em}
.pstat .l{font-size:9.5px;color:var(--muted);letter-spacing:.14em;text-transform:uppercase;margin-top:6px;font-weight:800}

/* ==== SHOP / PACKS ==== */
.shop-hero{position:relative;border-radius:24px;padding:40px 34px;margin-bottom:24px;overflow:hidden;
  background:
    radial-gradient(1200px 400px at 0% 0%, rgba(91,140,255,.3), transparent 60%),
    radial-gradient(1000px 500px at 100% 100%, rgba(160,92,255,.25), transparent 60%),
    linear-gradient(135deg,#050810 0%,#0a0f1c 60%,#050810 100%);
  border:1px solid rgba(91,140,255,.3);
  box-shadow:0 30px 80px rgba(0,0,0,.7),inset 0 1px 0 rgba(255,255,255,.05)}
.shop-hero::before{content:"";position:absolute;top:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(91,140,255,.8),rgba(160,92,255,.8),rgba(0,229,255,.8),transparent)}
.shop-hero-inner{position:relative;z-index:2}
.shop-hero h2{font-size:38px;font-weight:900;letter-spacing:-.04em;line-height:1.05;margin:0 0 12px;
  background:linear-gradient(135deg,#fff 0%,#8ab0ff 40%,#b39dff 70%,#4ad9ff 100%);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.shop-hero p{color:var(--muted);font-size:14px;line-height:1.6;max-width:540px;margin:0}
.shop-hero p b{color:#8ab0ff}
.shop-hero .ltc-tagline{display:inline-flex;align-items:center;gap:8px;padding:8px 16px;border-radius:99px;
  background:linear-gradient(135deg,rgba(61,123,209,.2),rgba(160,92,255,.15));
  border:1px solid rgba(91,140,255,.4);color:#8ab0ff;font-size:11px;font-weight:900;
  letter-spacing:.14em;text-transform:uppercase;margin-bottom:16px;
  box-shadow:0 0 30px rgba(91,140,255,.2)}
.shop-hero .ltc-tagline .dot{width:8px;height:8px;border-radius:50%;background:#4ad9ff;
  box-shadow:0 0 15px #4ad9ff;animation:pulse 1.4s infinite}
.shop-hero-stats{display:flex;gap:26px;flex-wrap:wrap;margin-top:22px}
.shop-hero-stat{display:flex;flex-direction:column;gap:4px}
.shop-hero-stat b{font-size:22px;font-weight:900;color:#fff;letter-spacing:-.02em}
.shop-hero-stat span{font-size:10px;color:var(--muted);letter-spacing:.16em;text-transform:uppercase;font-weight:800}

.shop-grid-v2{display:grid;gap:20px;grid-template-columns:repeat(auto-fill,minmax(280px,1fr))}
.pack{position:relative;border-radius:22px;padding:26px 24px 24px;overflow:hidden;
  background:linear-gradient(180deg,rgba(15,23,48,.9),rgba(8,12,24,.95));border:1px solid var(--line);
  transition:transform .3s cubic-bezier(.2,.8,.2,1),box-shadow .3s,border-color .3s;cursor:pointer;isolation:isolate}
.pack:hover{transform:translateY(-8px) scale(1.02);box-shadow:0 30px 70px rgba(91,140,255,.3)}
.pack::before{content:"";position:absolute;top:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(91,140,255,.6),transparent);opacity:0;transition:.3s}
.pack:hover::before{opacity:1}
.pack::after{content:"";position:absolute;top:-100px;right:-100px;width:250px;height:250px;border-radius:50%;
  background:radial-gradient(circle,rgba(91,140,255,.3),transparent 70%);filter:blur(25px);pointer-events:none;opacity:.7}
.pack[data-tier="test"]::after{background:radial-gradient(circle,rgba(255,204,102,.4),transparent 70%)}
.pack[data-tier="basic"]::after{background:radial-gradient(circle,rgba(46,229,157,.35),transparent 70%)}
.pack[data-tier="pro"]::after{background:radial-gradient(circle,rgba(160,92,255,.4),transparent 70%)}
.pack[data-tier="bulk"]::after{background:radial-gradient(circle,rgba(255,140,66,.4),transparent 70%)}
.pack .tier{position:absolute;top:18px;right:18px;font-size:9px;letter-spacing:.2em;text-transform:uppercase;
  font-weight:900;padding:6px 12px;border-radius:99px;
  background:rgba(91,140,255,.15);color:#8ab0ff;border:1px solid rgba(91,140,255,.35)}
.pack[data-tier="test"] .tier{background:rgba(255,204,102,.18);color:var(--warn);border-color:rgba(255,204,102,.45)}
.pack[data-tier="basic"] .tier{background:rgba(46,229,157,.15);color:var(--ok);border-color:rgba(46,229,157,.4)}
.pack[data-tier="pro"] .tier{background:rgba(160,92,255,.18);color:#b39dff;border-color:rgba(160,92,255,.45)}
.pack[data-tier="bulk"] .tier{background:rgba(255,140,66,.18);color:#ffa860;border-color:rgba(255,140,66,.4)}
.pack .hot{position:absolute;top:-1px;left:-1px;font-size:9px;letter-spacing:.16em;text-transform:uppercase;
  font-weight:900;padding:7px 14px;border-bottom-right-radius:14px;
  background:linear-gradient(135deg,#ff5c7a,#ff8c42);color:#fff;
  box-shadow:0 8px 24px rgba(255,92,122,.5)}
.pack .icon{width:54px;height:54px;border-radius:16px;display:flex;align-items:center;justify-content:center;
  font-size:24px;font-weight:900;margin-bottom:18px;color:#fff;position:relative;
  background:linear-gradient(135deg,#5b8cff,#a05cff);box-shadow:0 12px 30px rgba(91,140,255,.5),
  0 0 0 1px rgba(255,255,255,.08) inset}
.pack[data-tier="test"] .icon{background:linear-gradient(135deg,#ffcc66,#ff8c42);box-shadow:0 12px 30px rgba(255,204,102,.5)}
.pack[data-tier="basic"] .icon{background:linear-gradient(135deg,#2ee59d,#3d7bd1);box-shadow:0 12px 30px rgba(46,229,157,.4)}
.pack[data-tier="pro"] .icon{background:linear-gradient(135deg,#a05cff,#c084fc);box-shadow:0 12px 30px rgba(160,92,255,.5)}
.pack[data-tier="bulk"] .icon{background:linear-gradient(135deg,#ff8c42,#ff5c7a);box-shadow:0 12px 30px rgba(255,140,66,.5)}
.pack .label{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);font-weight:800}
.pack .cr{font-size:44px;font-weight:900;letter-spacing:-.05em;line-height:1;margin:8px 0 2px;
  background:linear-gradient(135deg,#fff,#8ab0ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.pack .cr small{font-size:16px;font-weight:800;color:var(--muted);-webkit-text-fill-color:var(--muted);margin-left:4px}
.pack .eur{font-size:22px;font-weight:900;color:var(--ok);margin:12px 0 4px}
.pack .ltc-amt{font-size:11px;color:var(--muted);font-family:'JetBrains Mono',monospace;
  padding:6px 11px;background:rgba(61,123,209,.12);border-radius:9px;display:inline-block;
  margin-bottom:18px;border:1px solid rgba(61,123,209,.2)}
.pack .percr{font-size:11px;color:var(--muted);margin-top:8px}
.pack .btn-buy{width:100%;padding:13px;border:0;border-radius:13px;font-weight:900;font-size:13px;cursor:pointer;
  background:linear-gradient(135deg,#4d7fff,#7a5cff);color:#fff;letter-spacing:.02em;
  box-shadow:0 12px 30px rgba(91,140,255,.4),0 0 0 1px rgba(255,255,255,.05) inset;transition:.2s;font-family:inherit}
.pack[data-tier="test"] .btn-buy{background:linear-gradient(135deg,#ffcc66,#ff8c42);box-shadow:0 12px 30px rgba(255,204,102,.4);color:#1a1206}
.pack[data-tier="basic"] .btn-buy{background:linear-gradient(135deg,#2ee59d,#1ea97a)}
.pack[data-tier="pro"] .btn-buy{background:linear-gradient(135deg,#a05cff,#c084fc)}
.pack[data-tier="bulk"] .btn-buy{background:linear-gradient(135deg,#ff8c42,#ff5c7a)}
.pack .btn-buy:hover{filter:brightness(1.15);transform:translateY(-2px)}

/* ==== ORDER PANEL ==== */
.order-panel{margin-top:24px;border-radius:24px;padding:34px;position:relative;overflow:hidden;
  background:
    radial-gradient(800px 300px at 100% 0%, rgba(160,92,255,.2), transparent 60%),
    linear-gradient(180deg,rgba(15,23,48,.95),rgba(8,12,24,.95));
  border:1px solid rgba(91,140,255,.3);box-shadow:0 30px 80px rgba(0,0,0,.6)}
.order-panel::before{content:"";position:absolute;top:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(91,140,255,.7),rgba(160,92,255,.7),transparent)}
.order-panel h3{font-size:20px;font-weight:900;margin-bottom:22px;display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.order-grid{display:grid;grid-template-columns:1.2fr 1fr;gap:30px;align-items:start}
@media(max-width:700px){.order-grid{grid-template-columns:1fr}}
.order-kv{display:flex;justify-content:space-between;padding:13px 0;
  border-bottom:1px dashed rgba(91,140,255,.15);font-size:13px}
.order-kv span:first-child{color:var(--muted);font-weight:600}
.order-kv span:last-child{font-weight:800}
.addr-box{background:rgba(3,5,10,.8);border:1px solid rgba(91,140,255,.4);
  border-radius:16px;padding:16px;margin:16px 0;
  box-shadow:inset 0 0 40px rgba(91,140,255,.08),0 0 20px rgba(91,140,255,.1)}
.addr-box .lbl{font-size:10px;letter-spacing:.18em;text-transform:uppercase;
  color:#8ab0ff;font-weight:900;margin-bottom:10px;display:flex;justify-content:space-between;align-items:center}
.addr-box code{display:block;font-size:12px;word-break:break-all;color:#fff;
  font-family:'JetBrains Mono',monospace;line-height:1.7;font-weight:600}
.addr-box .row{display:flex;gap:9px;margin-top:12px}
.qr-wrap{display:flex;flex-direction:column;align-items:center;gap:14px;
  padding:24px;background:rgba(3,5,10,.6);border:1px solid var(--line);border-radius:20px}
.qr-wrap img{border-radius:16px;background:#fff;padding:14px;
  box-shadow:0 20px 60px rgba(91,140,255,.4),0 0 0 1px rgba(91,140,255,.4);
  animation:qrglow 3s ease-in-out infinite}
@keyframes qrglow{
  0%,100%{box-shadow:0 20px 60px rgba(91,140,255,.4),0 0 0 1px rgba(91,140,255,.4)}
  50%{box-shadow:0 20px 70px rgba(160,92,255,.6),0 0 0 1px rgba(160,92,255,.6)}
}
.qr-wrap .amount{font-size:24px;font-weight:900;color:#fff;font-family:'JetBrains Mono',monospace;
  letter-spacing:.02em;background:linear-gradient(135deg,#fff,#8ab0ff);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.qr-wrap .hint{font-size:11px;color:var(--muted);text-align:center;line-height:1.6}

.status-pill{display:inline-flex;align-items:center;gap:8px;padding:7px 16px;border-radius:99px;
  font-size:11px;font-weight:900;letter-spacing:.1em;text-transform:uppercase}
.status-pill.pending{background:rgba(255,204,102,.15);color:var(--warn);border:1px solid rgba(255,204,102,.4)}
.status-pill.pending::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--warn);
  animation:pulse 1.4s ease-in-out infinite}
.status-pill.paid{background:rgba(46,229,157,.15);color:var(--ok);border:1px solid rgba(46,229,157,.4);
  box-shadow:0 0 20px rgba(46,229,157,.2)}
.status-pill.cancelled{background:rgba(255,92,122,.15);color:var(--bad);border:1px solid rgba(255,92,122,.4)}

.progress-steps{display:flex;gap:9px;margin:20px 0 24px}
.step{flex:1;height:5px;border-radius:99px;background:rgba(91,140,255,.12)}
.step.active{background:linear-gradient(90deg,#4d7fff,#7a5cff,#00e5ff);background-size:200% 100%;
  animation:shine 3s linear infinite;box-shadow:0 0 15px rgba(91,140,255,.7)}
.trust-row{display:flex;gap:16px;flex-wrap:wrap;margin-top:24px;opacity:.8}
.trust-item{display:flex;align-items:center;gap:8px;font-size:11px;color:var(--muted);font-weight:700}
.trust-item .ic{color:#8ab0ff;font-size:15px}
.copy-btn{background:rgba(91,140,255,.15);border:1px solid rgba(91,140,255,.35);color:var(--acc);
  padding:7px 12px;border-radius:9px;font-size:11px;font-weight:800;cursor:pointer;white-space:nowrap;
  transition:.2s;font-family:inherit}
.copy-btn:hover{background:rgba(91,140,255,.25);box-shadow:0 0 15px rgba(91,140,255,.3)}
.watch-badge{display:inline-flex;align-items:center;gap:8px;padding:7px 14px;border-radius:99px;
  background:rgba(46,229,157,.12);border:1px solid rgba(46,229,157,.35);
  color:var(--ok);font-size:10.5px;font-weight:900;letter-spacing:.1em;text-transform:uppercase;
  box-shadow:0 0 20px rgba(46,229,157,.15)}
.watch-badge .dot{width:8px;height:8px;border-radius:50%;background:var(--ok);
  box-shadow:0 0 12px var(--ok);animation:pulse 1.4s ease-in-out infinite}
.countdown-box{padding:14px 16px;border-radius:14px;margin:16px 0;
  background:linear-gradient(135deg,rgba(255,204,102,.15),rgba(255,140,66,.1));
  border:1px solid rgba(255,204,102,.4);text-align:center}
.countdown-box .cd-label{font-size:10px;letter-spacing:.18em;text-transform:uppercase;
  color:var(--warn);font-weight:900;margin-bottom:8px}
.countdown-box .cd-time{font-size:30px;font-weight:900;letter-spacing:-.02em;
  font-family:'JetBrains Mono',monospace;color:var(--warn)}
.countdown-box.urgent{background:linear-gradient(135deg,rgba(255,92,122,.18),rgba(255,140,66,.12));
  border-color:rgba(255,92,122,.5);animation:pulse 1.4s infinite}
.countdown-box.urgent .cd-label,.countdown-box.urgent .cd-time{color:var(--bad)}

/* ==== TABS ==== */
.tabs-bar{display:flex;gap:6px;margin-bottom:20px;padding:6px;background:rgba(3,5,10,.6);
  border-radius:15px;border:1px solid var(--line);width:fit-content;flex-wrap:wrap}
.tab{padding:10px 20px;border-radius:11px;font-size:13px;font-weight:800;cursor:pointer;
  color:var(--muted);transition:.15s;user-select:none}
.tab:hover{color:var(--text);background:rgba(91,140,255,.08)}
.tab.active{background:linear-gradient(135deg,#4d7fff,#7a5cff);color:#fff;
  box-shadow:0 8px 24px rgba(91,140,255,.4)}

/* ==== BOT CARD ==== */
.bot-card{position:relative;border-radius:22px;padding:30px;overflow:hidden;margin-bottom:20px;
  background:
    radial-gradient(700px 300px at 100% 0%, rgba(46,229,157,.12), transparent 60%),
    linear-gradient(180deg,rgba(15,23,48,.95),rgba(8,12,24,.95));
  border:1px solid rgba(46,229,157,.25);
  box-shadow:0 25px 70px rgba(0,0,0,.5)}
.bot-card::before{content:"";position:absolute;top:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(46,229,157,.7),transparent)}
.bot-card h3{font-size:18px;font-weight:900;margin-bottom:10px;display:flex;align-items:center;gap:12px}
.bot-card h3::before{content:"";width:4px;height:18px;border-radius:2px;
  background:linear-gradient(180deg,#2ee59d,#5b8cff);box-shadow:0 0 15px #2ee59d}
.bot-steps{font-size:12.5px;color:var(--muted);line-height:2;margin:16px 0 20px;
  padding:18px;background:rgba(3,5,10,.6);border-radius:14px;border:1px solid var(--line)}
.bot-steps b{color:#8ab0ff}
.bot-steps code{background:rgba(91,140,255,.12);padding:3px 8px;border-radius:6px;color:#8ab0ff;
  font-family:'JetBrains Mono',monospace;font-size:11.5px}

/* ==== KV ROWS ==== */
.kv{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid var(--line);font-size:13px;gap:10px;align-items:center}
.kv:last-child{border-bottom:0}
.kv span:first-child{color:var(--muted);font-weight:600}
.kv span:last-child{font-weight:800;text-align:right}

/* ==== SWITCH ==== */
.switch{position:relative;display:inline-block;width:46px;height:26px;flex-shrink:0}
.switch input{opacity:0;width:0;height:0}
.slider{position:absolute;cursor:pointer;top:0;left:0;right:0;bottom:0;
  background:var(--line2);border-radius:26px;transition:.25s;box-shadow:inset 0 2px 6px rgba(0,0,0,.4)}
.slider:before{content:"";position:absolute;height:20px;width:20px;left:3px;bottom:3px;
  background:#fff;border-radius:50%;transition:.25s;box-shadow:0 2px 8px rgba(0,0,0,.4)}
input:checked+.slider{background:linear-gradient(135deg,#2ee59d,#5b8cff);
  box-shadow:0 0 15px rgba(46,229,157,.4),inset 0 2px 6px rgba(0,0,0,.3)}
input:checked+.slider:before{transform:translateX(20px)}

/* ==== CHART ==== */
.chart{display:flex;align-items:flex-end;gap:8px;height:160px;padding:18px 8px 0;position:relative}
.chart::before{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(91,140,255,.3),transparent)}
.chart .col{flex:1;background:linear-gradient(180deg,#5b8cff,rgba(91,140,255,.15));
  border-radius:8px 8px 0 0;min-height:4px;position:relative;transition:.3s cubic-bezier(.2,.8,.2,1)}
.chart .col::before{content:"";position:absolute;top:0;left:0;right:0;height:2px;
  background:linear-gradient(90deg,#00e5ff,#fff);border-radius:99px;box-shadow:0 0 12px #00e5ff;opacity:.8}
.chart .col:hover{filter:brightness(1.4);transform:scaleY(1.05)}
.chart .col .lbl{position:absolute;bottom:-22px;left:50%;transform:translateX(-50%);
  font-size:9.5px;color:var(--muted);white-space:nowrap;font-weight:700}

/* ==== MISC ==== */
.empty{padding:50px 20px;text-align:center;color:var(--muted);font-size:13px;font-weight:600}
.avatar-sm{width:28px;height:28px;border-radius:9px;display:inline-flex;align-items:center;
  justify-content:center;font-size:10px;font-weight:900;color:#fff;
  background:linear-gradient(135deg,#5b8cff,#a05cff)}
.muted{color:var(--muted);font-size:12px}
.ok{color:var(--ok)}.bad{color:var(--bad)}.warn{color:var(--warn)}
.view{display:none;animation:fade .3s}
.view.active{display:block}
@keyframes fade{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}

/* ==== TOAST ==== */
.toast{position:fixed;bottom:24px;right:24px;z-index:200;background:var(--card2);
  border:1px solid var(--line);padding:15px 20px;border-radius:15px;font-size:13px;
  box-shadow:0 20px 60px rgba(0,0,0,.6),0 0 40px rgba(91,140,255,.15);
  transform:translateY(100px);opacity:0;transition:.3s cubic-bezier(.2,.8,.2,1);
  font-weight:700;max-width:360px;backdrop-filter:blur(14px)}
.toast.show{transform:translateY(0);opacity:1}
.toast.ok{border-color:rgba(46,229,157,.5);color:var(--ok);box-shadow:0 20px 60px rgba(0,0,0,.6),0 0 40px rgba(46,229,157,.25)}
.toast.err{border-color:rgba(255,92,122,.5);color:var(--bad);box-shadow:0 20px 60px rgba(0,0,0,.6),0 0 40px rgba(255,92,122,.25)}

.live-dot-on{color:var(--ok);animation:pulse 1.6s infinite;font-weight:900}
.live-dot-off{color:var(--bad);font-weight:900}
.live-dot-warn{color:var(--warn);font-weight:900}
.job-mode-name{font-weight:900;color:#8ab0ff;letter-spacing:.02em}

@media(max-width:600px){
  .shop-hero{padding:26px 20px}
  .shop-hero h2{font-size:26px}
  .pack .cr{font-size:36px}
  .order-panel{padding:24px 20px}
  .grid{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}
  .stat{padding:18px}
  .stat .v{font-size:24px}
}
</style>
<link rel="stylesheet" href="/static/checker_design.css">
</head>
<body>
<div class="bg-wrap">
  <div class="bg-grid"></div>
  <div class="bg-glow g1"></div>
  <div class="bg-glow g2"></div>
  <div class="bg-glow g3"></div>
  <div class="particles" id="particles"></div>
</div>

<div class="app">
  <aside class="sidebar" id="sidebar">
    <div class="sb-brand">
      <div class="sb-logo">C</div>
      <div class="sb-text">
        <div class="name">Checker</div>
        <div class="sub">Platform v19.0</div>
      </div>
    </div>
    <div class="nav-group">
      <div class="nav-label">Dashboard</div>
      <div class="nav-item active" data-view="v_overview"><span class="ic">◈</span>Übersicht</div>
      <div class="nav-item" data-view="v_stats"><span class="ic">▤</span>Statistiken</div>
    </div>
    <div class="nav-group">
      <div class="nav-label">User</div>
      <div class="nav-item" data-view="v_check"><span class="ic">▷</span>Check starten</div>
      <div class="nav-item" data-view="v_jobs"><span class="ic">☰</span>Meine Jobs</div>
      <div class="nav-item" data-view="v_hits"><span class="ic">◆</span>Meine Hits</div>
      <div class="nav-item" data-view="v_credits"><span class="ic">✦</span>Credits</div>
      <div class="nav-item" data-view="v_mybot"><span class="ic">➤</span>Mein Bot & Proxy</div>
      <div class="nav-item" data-view="v_apikeys"><span class="ic">⚿</span>API Keys</div>
    </div>
    <div class="nav-group">
      <div class="nav-label">Shop</div>
      <div class="nav-item" data-view="v_shop"><span class="ic">₿</span>Credits kaufen</div>
      <div class="nav-item" data-view="v_subs"><span class="ic">∞</span>Abos</div>
      <div class="nav-item" data-view="v_orders"><span class="ic">◰</span>Meine Bestellungen</div>
    </div>
    <div class="nav-group owner-only" style="display:none">
      <div class="nav-label">Owner</div>
      <div class="nav-item" data-view="v_online"><span class="ic">●</span>Online Nutzer<span class="badge ok" id="nav_online">0</span></div>
      <div class="nav-item" data-view="v_users"><span class="ic">◉</span>Nutzerverwaltung</div>
      <div class="nav-item" data-view="v_jobadmin"><span class="ic">▣</span>Alle Jobs</div>
      <div class="nav-item" data-view="v_shopadmin"><span class="ic">₿</span>Shop Orders<span class="badge" id="nav_shoppend">0</span></div>
      <div class="nav-item" data-view="v_subadmin"><span class="ic">∞</span>Abos verwalten</div>
      <div class="nav-item" data-view="v_log"><span class="ic">≡</span>Activity Log</div>
      <div class="nav-item" data-view="v_settings"><span class="ic">⚙</span>Einstellungen</div>
    </div>
    <div class="sb-footer">
      <div class="user-chip">
        <div class="avatar" id="u_av">?</div>
        <div style="min-width:0">
          <div class="name" id="u_name">-</div>
          <div class="role" id="u_role">user</div>
        </div>
      </div>
      <button class="btn btn-x" style="width:100%;margin-top:10px" onclick="location.href='/logout'">Logout</button>
    </div>
  </aside>
  <main class="main">
    <div class="topbar">
      <div style="display:flex;gap:12px;align-items:center">
        <button class="burger" onclick="document.getElementById('sidebar').classList.toggle('open')">☰</button>
        <div>
          <h2 id="page_title">Übersicht</h2>
          <div class="sub" id="page_sub">Willkommen zurück</div>
        </div>
      </div>
      <div class="pillrow">
        <div class="pill"><span class="dot"></span>online <b id="p_online">0</b></div>
        <div class="pill acc">credits <b id="p_bal">0</b></div>
        <div class="pill bot off" id="p_bot">bot <b>—</b></div>
        <div class="pill proxy off" id="p_proxy">proxy <b>—</b></div>
        <div class="pill sub" id="p_sub" style="display:none">abo <b>—</b></div>
        <div class="pill">tg <b id="p_tg">-</b></div>
      </div>
    </div>
    <div class="content">

      <div class="view active" id="v_overview">
        <div class="grid">
          <div class="stat"><div class="ic-bg">✦</div><div class="v" id="s_bal">0</div><div class="l">Credits</div></div>
          <div class="stat green"><div class="ic-bg">◆</div><div class="v" id="s_hits">0</div><div class="l">Meine Hits</div></div>
          <div class="stat purple"><div class="ic-bg">▷</div><div class="v" id="s_jobs">0</div><div class="l">Jobs gesamt</div></div>
          <div class="stat red"><div class="ic-bg">◈</div><div class="v" id="s_running">0</div><div class="l">Aktiv laufend</div></div>
        </div>
        <div class="grid" id="owner_grid" style="display:none">
          <div class="stat"><div class="v" id="g_users">0</div><div class="l">User gesamt</div></div>
          <div class="stat green"><div class="v" id="g_hits">0</div><div class="l">Hits total</div></div>
          <div class="stat purple"><div class="v" id="g_jobs">0</div><div class="l">Jobs total</div></div>
          <div class="stat red"><div class="v" id="g_bal">0</div><div class="l">Credits im Umlauf</div></div>
        </div>
        <div class="card">
          <h3>Aktivität <span class="hint">letzte 7 Tage · Hits</span></h3>
          <div class="chart" id="chart7"></div>
          <div style="height:26px"></div>
        </div>
        <div class="card">
          <h3>Letzte Jobs</h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>Mode / #ID</th><th>Status</th><th>Progress</th><th>Hits</th><th></th></tr></thead>
            <tbody id="ov_jobs"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_stats">
        <div class="grid">
          <div class="stat"><div class="v" id="st_total_jobs">0</div><div class="l">Jobs gesamt</div></div>
          <div class="stat green"><div class="v" id="st_done">0</div><div class="l">Abgeschlossen</div></div>
          <div class="stat purple"><div class="v" id="st_running">0</div><div class="l">Aktiv laufend</div></div>
          <div class="stat red"><div class="v" id="st_hits">0</div><div class="l">Hits 24h</div></div>
        </div>
        <div class="card"><h3>Jobs pro Mode</h3><div id="mode_stats"></div></div>
        <div class="card">
          <h3>Top Nutzer <span class="hint">nach Hits</span></h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>User</th><th>Rolle</th><th>Jobs</th><th>Hits</th><th>Credits</th></tr></thead>
            <tbody id="top_users"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_check">
        <div class="card">
          <h3>Neuen Check starten</h3>
          <div class="row" style="margin-bottom:16px">
            <input type="hidden" id="mode" value="">
          <div class="cd-wrap">
            <div class="cd-title">▷ Checker Auswahl</div>
            <div class="cd-sub">Kategorie &amp; Mode wählen</div>
            <div class="cd-info" id="cd-info" style="display:none">
              <div class="cd-ic" id="cd-info-ic">▷</div>
              <div>
                <div class="cd-lbl">Aktueller Mode</div>
                <div class="cd-nm" id="cd-info-nm">—</div>
              </div>
            </div>
            <div class="cd-tabs" id="cd-tabs"></div>
            <div class="cd-grid" id="cd-grid"></div>
            <div class="cd-start-wrap"><button type="button" class="cd-start" id="cd-start" disabled onclick="startCheck()">▷ Wähle einen Mode</button></div>
          </div>
          
            <input type="file" id="file" accept=".txt" style="flex:1;min-width:220px">
            
          </div>
          <div class="muted">Format: <code>email:pass</code> pro Zeile · <b>100 Credits / 1000 Accounts</b> · <b>Max 500 MB</b></div>
        </div>
        <div class="progress-card-wrap" id="jobbox" style="display:none">
          <div class="progress-card" id="jobcard">
            <div class="progress-inner">
              <div class="progress-head">
                <h3><span class="job-mode-name" id="jmode">—</span> · Job #<span id="jid">-</span></h3>
                <span class="progress-glow" id="jglow">RUNNING</span>
              </div>
              <div class="progress-bar-3d"><i id="jbar"></i></div>
              <div class="progress-stats">
                <div class="pstat"><div class="n" id="p_checked">0</div><div class="l">Checked</div></div>
                <div class="pstat"><div class="n ok" id="p_hits">0</div><div class="l">Hits</div></div>
                <div class="pstat"><div class="n bad" id="p_bad">0</div><div class="l">Bad Login</div></div>
                <div class="pstat"><div class="n warn" id="p_notarget">0</div><div class="l">No Target</div></div>
                <div class="pstat"><div class="n" id="p_err">0</div><div class="l">Errors</div></div>
                <div class="pstat"><div class="n" id="p_pct">0%</div><div class="l">Fortschritt</div></div>
              </div>
              <div class="progress-stats" id="p_extra_stats" style="display:none;margin-top:12px">
                <div class="pstat"><div class="n ok" id="p_money">0€</div><div class="l">Summe €</div></div>
                <div class="pstat"><div class="n" id="p_orders">0</div><div class="l" id="p_orders_lbl">Orders</div></div>
                <div class="pstat"><div class="n" id="p_2fa">0</div><div class="l">2FA Hits</div></div>
              </div>
              <div class="row" style="margin-top:18px;justify-content:flex-end">
                <button class="btn btn-r btn-sm" onclick="stopJob()">■ Stop</button>
                <button class="btn btn-ltc btn-sm" onclick="sendHitsTG()">➤ Mein Bot</button>
                <button class="btn btn-g btn-sm" onclick="dlHits()">↓ Safari</button>
                <button class="btn btn-p btn-sm" onclick="sendHitsClean()" style="background:linear-gradient(135deg,#2ee59d,#5b8cff);font-weight:900">🧹 Clean an Bot</button>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="view" id="v_jobs">
        <div class="card">
          <h3>Meine Jobs</h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>Mode / #ID</th><th>Status</th><th>Progress</th><th>Hits</th><th>Cost</th><th></th></tr></thead>
            <tbody id="jobs_table"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_hits">
        <div class="card">
          <h3>Meine Hits <span class="hint" id="hits_count"></span></h3>
          <div class="row" style="margin-bottom:16px">
            <select id="hits_filter" onchange="loadHits()">
              <option value="">Alle Modes</option>
              <option value="paypal">PayPal</option>
              <option value="amazon">Amazon</option>
              <option value="otto">Otto</option>
              <option value="zalando">Zalando</option>
              <option value="zalando_lounge">Zalando Lounge</option>
              <option value="temu">Temu</option>
              <option value="shein">SHEIN</option>
              <option value="aliexpress">AliExpress</option>
              <option value="tiktok_shop">TikTok Shop</option>
              <option value="hm">H&M</option>
              <option value="thalia">Thalia</option>
              <option value="lieferando">Lieferando</option>
              <option value="wolt">Wolt</option>
              <option value="rewe">REWE</option>
              <option value="picnic">Picnic</option>
              <option value="flaschenpost">Flaschenpost</option>
              <option value="mcdonalds">McDonald's</option>
              <option value="takeaway">Takeaway</option>
              <option value="deliveroo">Deliveroo</option>
              <option value="payback">Payback</option>
              <option value="lotto24">Lotto24</option>
              <option value="netflix">Netflix</option>
              <option value="psn">PSN</option>
              <option value="snapchat">Snapchat</option>
              <option value="garena">Garena</option>
              <option value="pubg">PUBG</option>
              <option value="airbnb">Airbnb</option>
              <option value="booking">Booking.com</option>
              <option value="eventim">Eventim</option>
              <option value="emmy">Emmy</option>
              <option value="uber">Uber</option>
              <option value="lime">Lime</option>
              <option value="sixt">Sixt</option>
              <option value="miles">Miles</option>
              <option value="freenow">FreeNow</option>
              <option value="cooltra">Cooltra</option>
              <option value="bahnbonus">BahnBonus</option>
              <option value="douglas">Douglas</option>
            </select>
            <button class="btn btn-ltc btn-sm" onclick="sendAllHitsTG()">➤ Alle an Bot</button>
            <button class="btn btn-g btn-sm" onclick="dlAllHits()">↓ Alle als Datei</button>
            <button class="btn btn-p btn-sm" onclick="sendAllHitsClean()" style="background:linear-gradient(135deg,#2ee59d,#5b8cff);font-weight:900">🧹 Clean an Bot</button>
          </div>
          <div class="tbl-wrap">
            <table><thead><tr><th>Mode</th><th>Email</th><th>Info</th><th>2FA</th><th>Alive</th><th>Datum</th></tr></thead>
            <tbody id="hits_table"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_credits">
        <div class="grid">
          <div class="stat"><div class="v" id="c_bal">0</div><div class="l">Aktuell</div></div>
          <div class="stat red"><div class="v" id="c_spent">0</div><div class="l">Ausgegeben</div></div>
          <div class="stat green"><div class="v" id="c_earned">0</div><div class="l">Erhalten</div></div>
        </div>
        <div class="card">
          <h3>Transaktionen</h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>Datum</th><th>Art</th><th>Betrag</th><th>Balance</th><th>Notiz</th></tr></thead>
            <tbody id="tx_table"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_mybot">
        <div class="bot-card">
          <h3>➤ Eigenen Telegram-Bot verbinden</h3>
          <p class="muted" style="line-height:1.7">
            Trage den Token deines <b>eigenen</b> Telegram-Bots ein. Wenn ein Check fertig ist, schickt die Plattform die Hits als <b>.txt</b> an dich — direkt über <b>deinen</b> Bot.
          </p>
          <div class="bot-steps">
            <b>So bekommst du einen Token:</b><br>
            1. Telegram → <b>@BotFather</b> anschreiben<br>
            2. <code>/newbot</code> senden → Name + Username wählen<br>
            3. BotFather gibt dir einen Token wie <code>123456:ABC-DEF...</code><br>
            4. Token unten einfügen → Speichern<br>
            5. Deinen neuen Bot in Telegram einmal <code>/start</code> schreiben<br>
            6. Danach im Bot <code>/help</code> für alle Befehle
          </div>
          <div class="row" style="margin-bottom:16px">
            <input id="my_bot_token" type="password" placeholder="123456:ABC-DEF..." style="flex:1;min-width:260px" autocomplete="off">
            <button class="btn btn-p" onclick="saveMyBot()">✦ Speichern</button>
            <button class="btn btn-g" onclick="testMyBot()">➤ Test</button>
            <button class="btn btn-r" onclick="clearMyBot()">✕ Entfernen</button>
          </div>
          <div class="kv"><span>Status</span><span id="my_bot_status">-</span></div>
          <div class="kv"><span>Aktueller Token</span><span id="my_bot_masked" class="mono" style="font-size:11px">-</span></div>
          <div class="kv"><span>Bot-Name</span><span id="my_bot_name">-</span></div>
          <div class="kv"><span>Bot-Username</span><span id="my_bot_username">-</span></div>
          <div class="kv"><span>Empfänger (deine TG-ID)</span><span id="my_bot_target" class="mono">-</span></div>
        </div>
        <div class="bot-card" style="background:radial-gradient(700px 300px at 100% 0%, rgba(160,92,255,.14), transparent 60%),linear-gradient(180deg,rgba(15,23,48,.95),rgba(8,12,24,.95));border-color:rgba(160,92,255,.25)">
          <h3 style="--accent:160,92,255">🌐 Proxy Pool <span class="hint" style="margin-left:auto;font-weight:600">optional</span></h3>
          <p class="muted" style="line-height:1.7">
            Füge proxies ein um deine IMAP-Checks über andere IPs zu routen — <b>reduziert Bans</b> bei großen Jobs.<br>
            Formate: <code>host:port</code> · <code>host:port:user:pass</code> · <code>user:pass@host:port</code> · <code>http://user:pass@host:port</code><br>
            <b>Hinweis:</b> SOCKS5 braucht <code>pip install pysocks</code>.
          </p>
          <div class="row" style="margin-bottom:16px">
            <button class="btn btn-p" onclick="addProxies()">✦ Proxies hinzufügen</button>
            <button class="btn btn-x" onclick="loadProxies()">⟳ Refresh</button>
            <button class="btn btn-r" onclick="clearProxies()">✕ Alle löschen</button>
          </div>
          <textarea id="proxy_input" placeholder="proxy1.com:8080&#10;proxy2.com:8080:user:pass&#10;http://user:pass@proxy3.com:3128&#10;user:pass@proxy4.com:1080"></textarea>
          <div id="proxy_list" style="margin-top:14px"></div>
          <div class="kv" style="margin-top:10px"><span>Global Proxy-Mode</span><span id="proxy_global">-</span></div>
        </div>
      </div>

      <div class="view" id="v_shop">
        <div class="shop-hero">
          <div class="shop-hero-inner">
            <div>
              <div class="ltc-tagline"><span class="dot"></span>Litecoin Payment Gateway · Auto-Erkennung</div>
              <h2>Credits kaufen.<br>Sofort. Sicher. Anonym.</h2>
              <p>Bezahle mit <b>Litecoin (LTC)</b> und schalte Credits in Sekunden frei. Das System prüft die Blockchain <b>automatisch</b>.</p>
              <div class="shop-hero-stats">
                <div class="shop-hero-stat"><b id="sh_rate">-</b><span>LTC / EUR · <span id="sh_live_dot" style="color:var(--bad)">● offline</span></span></div>
                <div class="shop-hero-stat"><b id="sh_packs">5</b><span>Pakete</span></div>
                <div class="shop-hero-stat"><b id="sh_ttl">30min</b><span>Zahlungsfenster</span></div>
              </div>
            </div>
          </div>
          <div class="trust-row">
            <div class="trust-item"><span class="ic">◆</span>On-chain verifiziert</div>
            <div class="trust-item"><span class="ic">◆</span>Auto-Watcher alle 25s</div>
            <div class="trust-item"><span class="ic">◆</span>Live-Kurs via CoinGecko</div>
          </div>
        </div>
        <div class="shop-grid-v2" id="shop_grid"></div>
        <div class="order-panel" id="order_box" style="display:none">
          <h3>
            <span>Bestellung #<span id="ob_id">-</span></span>
            <span class="watch-badge"><span class="dot"></span>Auto-Watch</span>
            <span class="status-pill pending" id="ob_status_pill" style="margin-left:auto">pending</span>
          </h3>
          <div class="progress-steps"><div class="step active"></div><div class="step" id="step2"></div><div class="step" id="step3"></div></div>
          <div class="countdown-box" id="ob_countdown_box">
            <div class="cd-label">⏱ Zahlungsfenster läuft ab in</div>
            <div class="cd-time" id="ob_countdown">—</div>
          </div>
          <div class="order-grid">
            <div>
              <div class="order-kv"><span>Paket</span><span id="ob_pkg">-</span></div>
              <div class="order-kv"><span>Credits</span><span id="ob_cr">-</span></div>
              <div class="order-kv"><span>Betrag (EUR)</span><span id="ob_eur">-</span></div>
              <div class="order-kv"><span>Menge (LTC)</span><span id="ob_ltc">-</span></div>
              <div class="order-kv"><span>Status</span><span id="ob_status">-</span></div>
              <div class="order-kv"><span>Erstellt</span><span id="ob_created">-</span></div>
              <div class="addr-box">
                <div class="lbl"><span>Litecoin Adresse</span><span style="color:var(--ok)">● live</span></div>
                <code id="ob_addr">-</code>
                <div class="row">
                  <button class="copy-btn" onclick="copyAddr()">Copy Adresse</button>
                  <button class="copy-btn" onclick="copyAmount()">Copy Betrag</button>
                </div>
              </div>
              <div class="row" style="margin-top:16px">
                <button class="btn btn-g btn-sm" onclick="checkOrder()">⟳ Sofort prüfen</button>
                <button class="btn btn-x btn-sm" onclick="cancelOrder()">✕ Abbrechen</button>
                <button class="btn btn-x btn-sm" onclick="openExplorer()">↗ Explorer</button>
              </div>
            </div>
            <div class="qr-wrap">
              <img id="ob_qr" src="" width="200" height="200" alt="LTC QR">
              <div class="amount" id="ob_qr_amount">- LTC</div>
              <div class="hint">Scanne mit deiner Wallet<br>und sende exakt diesen Betrag</div>
            </div>
          </div>
        </div>
        <div class="card">
          <h3>Meine Bestellungen</h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>#</th><th>Paket</th><th>Credits</th><th>EUR</th><th>LTC</th><th>Status</th><th>Datum</th><th></th></tr></thead>
            <tbody id="shop_orders_mine"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_subs">
        <div class="shop-hero">
          <div class="shop-hero-inner">
            <div>
              <div class="ltc-tagline"><span class="dot"></span>Monthly Subscriptions · Auto-Renew</div>
              <h2>Abos.<br>Credits jeden Monat.</h2>
              <p>Wähle ein Abo und bekomme automatisch jeden Monat Credits. Pro und VIP kommen mit Priority-Queue.</p>
              <div class="shop-hero-stats">
                <div class="shop-hero-stat"><b id="sub_count">3</b><span>Pläne</span></div>
                <div class="shop-hero-stat"><b>30</b><span>Tage Laufzeit</span></div>
                <div class="shop-hero-stat"><b>∞</b><span>Auto-Renew</span></div>
              </div>
            </div>
          </div>
          <div class="trust-row">
            <div class="trust-item"><span class="ic">◆</span>Monatliche Credits</div>
            <div class="trust-item"><span class="ic">◆</span>Priority Queue</div>
            <div class="trust-item"><span class="ic">◆</span>LTC Zahlung</div>
          </div>
        </div>
        <div class="tabs-bar" style="margin-bottom:24px">
          <div class="tab active" onclick="showSubTab('plans', this)">📦 Pläne</div>
          <div class="tab" onclick="showSubTab('mine', this)">🎫 Meine Abos</div>
        </div>
        <div id="sub_tab_plans"><div class="shop-grid-v2" id="subs_grid"></div></div>
        <div id="sub_tab_mine" style="display:none">
          <div class="card">
            <h3>Meine Abos <span class="hint" id="my_sub_count"></span></h3>
            <div class="tbl-wrap">
              <table><thead><tr><th>#</th><th>Plan</th><th>Cr/Monat</th><th>Preis</th><th>Status</th><th>Läuft bis</th><th></th></tr></thead>
              <tbody id="my_subs_table"></tbody></table>
            </div>
          </div>
        </div>
        <div class="order-panel" id="sub_order_box" style="display:none">
          <h3>
            <span>Abo #<span id="so_id">-</span></span>
            <span class="watch-badge"><span class="dot"></span>Auto-Watch</span>
            <span class="status-pill pending" id="so_status_pill" style="margin-left:auto">pending</span>
          </h3>
          <div class="order-grid">
            <div>
              <div class="order-kv"><span>Plan</span><span id="so_plan">-</span></div>
              <div class="order-kv"><span>Credits/Monat</span><span id="so_cr">-</span></div>
              <div class="order-kv"><span>Preis (EUR)</span><span id="so_eur">-</span></div>
              <div class="order-kv"><span>Menge (LTC)</span><span id="so_ltc">-</span></div>
              <div class="order-kv"><span>Status</span><span id="so_status">-</span></div>
              <div class="order-kv"><span>Läuft bis</span><span id="so_expires">-</span></div>
              <div class="addr-box">
                <div class="lbl"><span>Litecoin Adresse</span><span style="color:var(--ok)">● live</span></div>
                <code id="so_addr">-</code>
                <div class="row">
                  <button class="copy-btn" onclick="copySubAddr()">Copy Adresse</button>
                  <button class="copy-btn" onclick="copySubAmount()">Copy Betrag</button>
                </div>
              </div>
              <div class="row" style="margin-top:16px">
                <button class="btn btn-g btn-sm" onclick="checkSub()">⟳ Sofort prüfen</button>
                <button class="btn btn-x btn-sm" onclick="closeSubOrder()">✕ Schließen</button>
              </div>
            </div>
            <div class="qr-wrap">
              <img id="so_qr" src="" width="200" height="200" alt="LTC QR">
              <div class="amount" id="so_qr_amount">- LTC</div>
              <div class="hint">Scanne mit deiner Wallet<br>und sende exakt diesen Betrag</div>
            </div>
          </div>
        </div>
      </div>

      <div class="view" id="v_orders">
        <div class="card">
          <h3>Meine Bestellungen</h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>#</th><th>Paket</th><th>Credits</th><th>EUR</th><th>LTC</th><th>Status</th><th>Datum</th><th></th></tr></thead>
            <tbody id="orders_table"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_online">
        <div class="card">
          <h3>Online Nutzer <span class="hint">aktiv in letzten 5 Min</span></h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>Status</th><th>User</th><th>TG-ID</th><th>Username</th><th>Rolle</th><th>Hits</th><th>Letzter Ping</th><th>IP</th></tr></thead>
            <tbody id="online_table"></tbody></table>
          </div>
        </div>
        <div class="card">
          <h3>Alle bekannten Nutzer</h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>Status</th><th>User</th><th>TG-ID</th><th>Rolle</th><th>Jobs</th><th>Hits</th><th>Credits</th><th>Letzter Login</th></tr></thead>
            <tbody id="known_table"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_users">
        <div class="card">
          <h3>Credits verwalten</h3>
          <div class="row">
            <input id="g_tg" placeholder="TG-ID" style="width:170px">
            <input id="g_amt" type="number" placeholder="+/- Credits" style="width:160px">
            <input id="g_note" placeholder="Notiz (optional)" style="flex:1;min-width:180px">
            <button class="btn btn-p" onclick="gift()">✦ Senden</button>
          </div>
        </div>
        <div class="card">
          <h3>Rolle setzen <span class="hint">nur Owner</span></h3>
          <div class="row">
            <input id="r_tg" placeholder="TG-ID" style="width:170px">
            <select id="r_role" style="min-width:160px">
              <option value="user">user</option>
              <option value="admin">admin</option>
            </select>
            <button class="btn btn-p" onclick="setRole()">Setzen</button>
          </div>
        </div>
        <div class="card">
          <h3>Nutzerverwaltung</h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>ID</th><th>User</th><th>TG-ID</th><th>Rolle</th><th>Balance</th><th>Hits</th><th>Bot</th><th>Status</th><th>Aktionen</th></tr></thead>
            <tbody id="users_table"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_jobadmin">
        <div class="card">
          <h3>Alle Jobs <span class="hint">Live-Übersicht</span></h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>Mode / #ID</th><th>User</th><th>Status</th><th>Progress</th><th>Hits</th><th></th></tr></thead>
            <tbody id="all_jobs"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_shopadmin">
        <div class="card">
          <h3>Shop Bestellungen <span class="hint">Auto-Watcher läuft</span></h3>
          <div class="row" style="margin-bottom:16px">
            <select id="so_filter" onchange="loadShopOrders()">
              <option value="">Alle</option>
              <option value="pending">Pending</option>
              <option value="paid">Bezahlt</option>
              <option value="cancelled">Storniert</option>
            </select>
            <button class="btn btn-x btn-sm" onclick="loadShopOrders()">⟳ Refresh</button>
          </div>
          <div class="tbl-wrap">
            <table><thead><tr><th>#</th><th>User</th><th>Paket</th><th>Cr</th><th>EUR</th><th>LTC</th><th>Status</th><th>TX</th><th>Datum</th><th></th></tr></thead>
            <tbody id="shop_orders_table"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_subadmin">
        <div class="card">
          <h3>Alle Abos <span class="hint">Live-Übersicht</span></h3>
          <div class="row" style="margin-bottom:16px">
            <button class="btn btn-x btn-sm" onclick="loadAllSubs()">⟳ Refresh</button>
          </div>
          <div class="tbl-wrap">
            <table><thead><tr><th>#</th><th>User</th><th>Plan</th><th>Cr/Monat</th><th>Preis</th><th>Status</th><th>Auto-Renew</th><th>Läuft bis</th><th>Aktion</th></tr></thead>
            <tbody id="all_subs_table"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_log">
        <div class="card">
          <h3>Activity Log</h3>
          <div class="tbl-wrap">
            <table><thead><tr><th>Zeit</th><th>User</th><th>Kind</th><th>Detail</th><th>IP</th></tr></thead>
            <tbody id="log_table"></tbody></table>
          </div>
        </div>
      </div>

      <div class="view" id="v_apikeys">
        <div class="card">
          <h3>API Keys <span class="hint">für deine eigenen Tools und Systeme</span></h3>
          <p class="muted" style="line-height:1.7;margin-bottom:18px">
            Erstelle API-Keys, um von deinen eigenen Apps, Scripts oder Websites auf deinen Checker zuzugreifen.
            Der Key wird <b>nur einmal</b> angezeigt — speichere ihn sofort an einem sicheren Ort.
          </p>
          <div class="row" style="margin-bottom:18px">
            <input id="new_key_label" placeholder="Label (z. B. Meine-App)" style="flex:1;min-width:200px">
            <input id="new_key_rl" type="number" placeholder="Rate limit / min" value="60" style="width:170px">
            <button class="btn btn-p" onclick="createApiKey()">✦ Key erstellen</button>
          </div>
          <div id="new_key_box" style="display:none;margin:16px 0;padding:18px;border-radius:14px;
               background:linear-gradient(135deg,rgba(255,204,102,.12),rgba(255,140,66,.08));
               border:1px solid rgba(255,204,102,.4)">
            <div style="font-size:11px;letter-spacing:.16em;text-transform:uppercase;
                 color:var(--warn);font-weight:800;margin-bottom:10px">
              ⚠ Neuen Key kopieren — wird nur einmal angezeigt!
            </div>
            <div class="addr-box" style="margin:0">
              <code id="new_key_value" class="mono" style="font-size:13px;user-select:text"></code>
            </div>
            <div class="row" style="margin-top:12px">
              <button class="btn btn-g btn-sm" onclick="copyNewKey()">Copy Key</button>
              <button class="btn btn-x btn-sm" onclick="hideNewKey()">✕ Ausblenden</button>
            </div>
          </div>
          <div class="tbl-wrap">
            <table>
              <thead><tr>
                <th>Prefix</th><th>Label</th><th>Rate</th><th>Calls</th>
                <th>Zuletzt</th><th>Status</th><th></th>
              </tr></thead>
              <tbody id="apikeys_table">
                <tr><td colspan="7" class="empty">Lade…</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        <div class="card">
          <h3>API Dokumentation <span class="hint">v1</span></h3>
          <div class="bot-steps">
            <b>Base URL:</b> <code>http://188.34.161.14:8080/api/v1</code><br>
            <b>Auth Header:</b> <code>Authorization: Bearer DEIN_KEY</code><br><br>
            <b>Endpoints:</b><br>
            <code>GET&nbsp;&nbsp;/me</code> — Account & Key-Info<br>
            <code>POST /job</code> — Neuen Job starten (JSON: mode, accounts[])<br>
            <code>GET&nbsp;&nbsp;/job/&lt;id&gt;</code> — Job-Status<br>
            <code>GET&nbsp;&nbsp;/job/&lt;id&gt;/hits</code> — Hits eines Jobs<br>
            <code>POST /job/&lt;id&gt;/stop</code> — Job stoppen<br>
            <code>GET&nbsp;&nbsp;/jobs</code> — Letzte Jobs<br>
            <code>GET&nbsp;&nbsp;/hits</code> — Alle Hits (optional ?mode=x&amp;limit=1000)<br>
            <code>GET&nbsp;&nbsp;/stats</code> — Statistik + Liste aller Modes<br>
          </div>
        </div>
      </div>
      <div class="view" id="v_settings">
        <div class="card">
          <h3>Login-Bot <span class="hint">schickt login-codes an alle user</span></h3>
          <div class="row" style="margin-bottom:16px">
            <input id="login_bot_token" type="password" placeholder="123456:ABC-DEF..." style="flex:1;min-width:260px" autocomplete="off">
            <button class="btn btn-p" onclick="saveLoginBot()">✦ Speichern</button>
            <button class="btn btn-g" onclick="testLoginBot()">➤ Test</button>
          </div>
          <div class="kv"><span>Status</span><span id="login_bot_status">-</span></div>
          <div class="kv"><span>Aktueller Token</span><span id="login_bot_masked" class="mono" style="font-size:11px">-</span></div>
          <div class="kv"><span>Bot-Name</span><span id="login_bot_name">-</span></div>
          <div class="kv"><span>Bot-Username</span><span id="login_bot_username">-</span></div>
          <div class="kv"><span>Login-Link</span><span id="login_bot_link" class="mono" style="font-size:11px">-</span></div>
        </div>
        <div class="card">
          <h3>Owner-Passwort</h3>
          <div class="row" style="margin-bottom:16px">
            <input id="owner_pw_old" type="password" placeholder="Aktuelles Passwort" style="flex:1;min-width:180px" autocomplete="off">
            <input id="owner_pw_new" type="password" placeholder="Neues Passwort" style="flex:1;min-width:180px" autocomplete="off">
            <button class="btn btn-p" onclick="changeOwnerPw()">✦ Ändern</button>
          </div>
          <div class="kv"><span>Passwort gesetzt</span><span id="owner_pw_status">-</span></div>
        </div>
        <div class="card">
          <h3>Proxy Modus <span class="hint">global an/aus</span></h3>
          <div class="kv"><span>Proxy Pool aktivieren</span>
            <label class="switch"><input type="checkbox" id="tog_proxy_global"><span class="slider"></span></label></div>
        </div>
        <div class="card">
          <h3>Benachrichtigungen</h3>
          <div class="kv"><span>Owner ping bei Verkauf</span>
            <label class="switch"><input type="checkbox" id="tog_owner_ping"><span class="slider"></span></label></div>
          <div class="kv"><span>Kunde ping bei Bestätigung</span>
            <label class="switch"><input type="checkbox" id="tog_user_ping"><span class="slider"></span></label></div>
        </div>
        <div class="card">
          <h3>System-Einstellungen</h3>
          <div class="kv"><span>Owner TG-ID</span><span id="set_owner">-</span></div>
          <div class="kv"><span>Online-Fenster</span><span id="set_window">-</span></div>
          <div class="kv"><span>Credits per 1000</span><span id="set_rate">-</span></div>
          <div class="kv"><span>Threads</span><span id="set_threads">-</span></div>
          <div class="kv"><span>LTC Adresse</span><span id="set_ltc" class="mono" style="font-size:11px">-</span></div>
          <div class="kv"><span>LTC Rate (live)</span><span id="set_ltc_live">-</span></div>
          <div class="kv"><span>LTC Watcher</span><span id="set_watcher">-</span></div>
          <div class="kv"><span>Shop Zahlungsfenster</span><span id="set_ttl">-</span></div>
          <div class="kv"><span>Version</span><span>v19.0</span></div>
        </div>
        <div class="card">
          <h3>Feature-Toggles</h3>
          <div class="kv"><span>Auto-Refresh Dashboard</span>
            <label class="switch"><input type="checkbox" checked id="set_auto"><span class="slider"></span></label></div>
          <div class="kv"><span>Browser-Notifications</span>
            <label class="switch"><input type="checkbox" id="set_notify"><span class="slider"></span></label></div>
        </div>
      </div>

    </div>
  </main>
</div>
<div class="toast" id="toast"></div>

<script>
const $=(id)=>document.getElementById(id);
let ME=null,CURRENT_JOB=null,CURRENT_JOB_DATA=null,AUTO_REFRESH=true,NOTIFY=false;
let CURRENT_ORDER=null,SHOP_PACKS=[],ORDER_TTL_MIN=30;
let SUB_PLANS=[],CURRENT_SUB=null,MY_SUBS=[];
const MODE_NAMES={
  payback:'Payback',lieferando:'Lieferando',rewe:'REWE',zalando:'Zalando',zalando_lounge:'Zalando Lounge',
  wolt:'Wolt',amazon:'Amazon',otto:'Otto',paypal:'PayPal',netflix:'Netflix',douglas:'Douglas',psn:'PSN',
  emmy:'Emmy',uber:'Uber',picnic:'Picnic',flaschenpost:'Flaschenpost',thalia:'Thalia',lotto24:'Lotto24',
  temu:'Temu',airbnb:'Airbnb',eventim:'Eventim',tiktok_shop:'TikTok Shop',shein:'SHEIN',mcdonalds:"McDonald's",
  aliexpress:'AliExpress',snapchat:'Snapchat',fashionette:'Fashionette',garena:'Garena',pubg:'PUBG Mobile',
  lime:'Lime',check24:'Check24',sixt:'Sixt',miles:'Miles',freenow:'FreeNow',takeaway:'Takeaway',
  deliveroo:'Deliveroo',cooltra:'Cooltra',booking:'Booking.com',bahnbonus:'BahnBonus',hm:'H&M',lidl:'Lidl',peek_cloppenburg:'Peek & Cloppenburg'
};
function toast(msg,kind="ok"){
  const t=$('toast');t.textContent=msg;t.className='toast show '+kind;
  clearTimeout(t._t);t._t=setTimeout(()=>t.className='toast',2800);
}
async function api(url,opts){try{const r=await fetch(url,opts);return await r.json()}catch(e){return{}}}
function fmt(n){return Math.floor(Number(n)||0).toLocaleString('de-DE');}
function esc(s){return String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function timeAgo(iso){
  if(!iso)return '-';
  const d=new Date(iso.endsWith('Z')?iso:iso+'Z');
  const s=Math.floor((Date.now()-d.getTime())/1000);
  if(s<60)return 'vor '+s+'s';if(s<3600)return 'vor '+Math.floor(s/60)+'m';
  if(s<86400)return 'vor '+Math.floor(s/3600)+'h';return 'vor '+Math.floor(s/86400)+'d';
}
function shortTime(iso){if(!iso)return '-';return iso.substring(0,16).replace('T',' ');}
function formatCountdown(iso){
  if(!iso)return '—';
  const d=new Date(iso.endsWith('Z')?iso:iso+'Z');
  const remaining=Math.floor((d.getTime()-Date.now())/1000);
  if(remaining<=0)return 'abgelaufen';
  const m=Math.floor(remaining/60);const s=remaining%60;
  return m+'m '+String(s).padStart(2,'0')+'s';
}
function tickCountdown(){
  if(!CURRENT_ORDER)return;
  const el=$('ob_countdown'),box=$('ob_countdown_box');
  if(!el)return;
  const cd=formatCountdown(CURRENT_ORDER.expires);
  el.textContent=cd;
  if(cd==='abgelaufen'){box.classList.add('urgent');el.textContent='ABGELAUFEN';}
  else{const m=parseInt(cd.split('m')[0])||0;if(m<2)box.classList.add('urgent');else box.classList.remove('urgent');}
}
function modeBadge(m){return `<span class="mode-badge m-${m}">${MODE_NAMES[m]||m}</span>`;}
function statusBadge(s){
  const map={running:'b-run',done:'b-done',stopped:'b-stop',pending:'b-warn',pending_payment:'b-warn',
    paid:'b-ok',cancelled:'b-bad',active:'b-ok',expired:'b-bad'};
  return `<span class="badge ${map[s]||'b-user'}">${s}</span>`;
}
function aliveBadge(a){
  if(a===-1||a===null||a===undefined)return '<span class="badge b-offline">?</span>';
  return a?'<span class="badge b-alive">ALIVE</span>':'<span class="badge b-dead">DEAD</span>';
}
document.querySelectorAll('.nav-item').forEach(el=>{
  el.addEventListener('click',()=>{
    document.querySelectorAll('.nav-item').forEach(x=>x.classList.remove('active'));
    el.classList.add('active');
    document.querySelectorAll('.view').forEach(x=>x.classList.remove('active'));
    const v=el.dataset.view;$(v).classList.add('active');
    $('page_title').textContent=el.textContent.trim().replace(/\d+$/,'');
    if(window.innerWidth<900)$('sidebar').classList.remove('open');
    loadView(v);
  });
});
function showView(v){const el=document.querySelector('.nav-item[data-view="'+v+'"]');if(el)el.click();}
function showSubTab(tab,el){
  document.querySelectorAll('#v_subs .tab').forEach(t=>t.classList.remove('active'));
  el.classList.add('active');
  $('sub_tab_plans').style.display=tab==='plans'?'':'none';
  $('sub_tab_mine').style.display=tab==='mine'?'':'none';
  if(tab==='mine')loadMySubs();
}
async function init(){
  const r=await api('/api/me');
  if(!r.ok){location.href='/login';return;}
  ME=r.user;
  $('u_av').textContent=(ME.display_name||ME.username||'U').substring(0,1).toUpperCase();
  $('u_name').textContent=ME.display_name||ME.username||('TG '+ME.tg_id);
  $('u_role').textContent=ME.role;
  $('p_tg').textContent=ME.tg_id;
  $('p_bal').textContent=fmt(ME.balance);
  updateBotPill(ME.has_bot);
  const isStaff=ME.role==='owner'||ME.role==='admin';
  document.querySelectorAll('.owner-only').forEach(x=>x.style.display=isStaff?'':'none');
  if(isStaff)$('owner_grid').style.display='grid';
  loadOverview();loadOnlineCount();loadActivityChart();
  renderCheckerDesign();
  loadShop();loadMyBot();loadSubPlans();loadSubStatus();
  if(isStaff){loadOnline();loadUsers();loadAllJobs();loadLog();loadShopOrders();loadAllSubs();}
  setInterval(()=>{if(AUTO_REFRESH&&!document.hidden)refreshLive();},15000);
  setInterval(()=>{if(!document.hidden)loadOnlineCount();},20000);
  setInterval(tickCountdown,1000);
  setInterval(()=>{if(!document.hidden)refreshLiveRate();},5000);
}
function updateBotPill(has){
  const p=$('p_bot');
  if(has){p.className='pill bot';p.innerHTML='bot <b>aktiv</b>';}
  else{p.className='pill bot off';p.innerHTML='bot <b>—</b>';}
}
async function refreshLive(){
  await loadOverview();
  if(CURRENT_JOB)await pollJob(CURRENT_JOB);
  if(CURRENT_ORDER)await pollOrder();
  if(CURRENT_SUB)await pollSub();
  if(ME&&(ME.role==='owner'||ME.role==='admin')){await loadOnline();await loadActivityChart();await loadShopOrders();await loadAllSubs();}
  await loadSubStatus();
}
function loadView(v){
  if(v==='v_overview'){loadOverview();loadActivityChart();}
  if(v==='v_stats')loadStats();
  if(v==='v_jobs')loadJobs();
  if(v==='v_hits')loadHits();
  if(v==='v_credits')loadCredits();
  if(v==='v_mybot'){loadMyBot();loadProxies();}
  if(v==='v_apikeys')loadApiKeys();
  if(v==='v_shop')loadShop();
  if(v==='v_subs'){loadSubPlans();loadMySubs();}
  if(v==='v_orders')loadMineOrders();
  if(v==='v_online'){loadOnline();loadKnown();}
  if(v==='v_users')loadUsers();
  if(v==='v_jobadmin')loadAllJobs();
  if(v==='v_shopadmin')loadShopOrders();
  if(v==='v_subadmin')loadAllSubs();
  if(v==='v_log')loadLog();
  if(v==='v_settings')loadSettings();
}
async function loadOverview(){
  const r=await api('/api/me/summary');if(!r.ok)return;
  $('s_bal').textContent=fmt(r.balance);$('p_bal').textContent=fmt(r.balance);
  $('s_hits').textContent=fmt(r.hits);$('s_jobs').textContent=fmt(r.jobs);
  $('s_running').textContent=fmt(r.running);
  if(r.stats){
    $('g_users').textContent=fmt(r.stats.users);$('g_hits').textContent=fmt(r.stats.hits);
    $('g_jobs').textContent=fmt(r.stats.jobs);$('g_bal').textContent=fmt(r.stats.total_balance);
    $('nav_shoppend').textContent=r.stats.shop_pending||0;
  }
  const jobs=r.recent_jobs||[];
  $('ov_jobs').innerHTML=jobs.length?jobs.map(j=>`<tr>
    <td>${modeBadge(j.mode)} <span class="muted">#${j.id}</span></td>
    <td>${statusBadge(j.status)}</td><td>${j.checked}/${j.total}</td><td>${j.hits}</td>
    <td><button class="btn btn-x btn-sm" onclick="openJob(${j.id})">Open</button></td>
  </tr>`).join(''):'<tr><td colspan="5" class="empty">Keine Jobs</td></tr>';
}
async function loadOnlineCount(){
  const r=await api('/api/online/count');
  if(r.ok){$('p_online').textContent=r.count;$('nav_online').textContent=r.count;}
}
async function loadActivityChart(){
  const r=await api('/api/stats/chart');if(!r.ok)return;
  const max=Math.max(1,...r.data.map(d=>d.count));
  $('chart7').innerHTML=r.data.map(d=>`<div class="col" style="height:${(d.count/max*100).toFixed(1)}%" title="${d.label}: ${d.count}"><span class="lbl">${d.label}</span></div>`).join('');
}
async function loadStats(){
  const r=await api('/api/stats/full');if(!r.ok)return;
  $('st_total_jobs').textContent=fmt(r.jobs_total);$('st_done').textContent=fmt(r.jobs_done);
  $('st_running').textContent=fmt(r.jobs_running);$('st_hits').textContent=fmt(r.hits_today);
  $('mode_stats').innerHTML=Object.entries(r.by_mode||{}).map(([m,c])=>`<div class="kv"><span>${modeBadge(m)}</span><span>${c} Jobs</span></div>`).join('')||'<div class="muted">Keine Daten</div>';
  $('top_users').innerHTML=(r.top_users||[]).map(u=>`<tr>
    <td><span class="avatar-sm">${(u.display_name||u.username||'U')[0].toUpperCase()}</span> ${esc(u.display_name||u.username||'TG '+u.tg_id)}</td>
    <td><span class="badge b-${u.role}">${u.role}</span></td>
    <td>${u.jobs_count}</td><td>${u.hits_count}</td><td>${fmt(u.balance)}</td>
  </tr>`).join('')||'<tr><td colspan="5" class="empty">Keine Daten</td></tr>';
}
async function startCheck(){
  const f=$('file').files[0];
  if(!f){toast('Bitte .txt Datei wählen','err');return;}
  const mode=$('mode').value;
  const fd=new FormData();fd.append('file',f);fd.append('mode',mode);
  const r=await api('/api/my/start',{method:'POST',body:fd});
  if(!r.ok){toast(r.error||'Fehler','err');return;}
  const modeName=MODE_NAMES[mode]||mode;
  toast(`${modeName} Check #${r.job_id} gestartet · ${r.count} Accounts`);
  CURRENT_JOB=r.job_id;$('jobbox').style.display='';
  $('jid').textContent=r.job_id;$('jmode').textContent=modeName;
  flipCard();pollJob(r.job_id);
}
function flipCard(){
  const c=$('jobcard');if(!c)return;
  c.classList.add('flipping');setTimeout(()=>c.classList.remove('flipping'),1300);
}
async function pollJob(jid){
  const r=await api('/api/job/'+jid);if(!r.ok)return;
  const j=r.job;
  const prevStatus=CURRENT_JOB_DATA?CURRENT_JOB_DATA.status:null;
  CURRENT_JOB_DATA=j;
  if($('jmode'))$('jmode').textContent=MODE_NAMES[j.mode]||j.mode.toUpperCase();
  const pct=j.total?(j.checked/j.total*100):0;
  $('jbar').style.width=pct.toFixed(1)+'%';
  $('p_checked').textContent=j.checked;$('p_hits').textContent=j.hits;
  $('p_bad').textContent=j.bad_login;$('p_notarget').textContent=j.no_target;
  $('p_err').textContent=j.connect_err;$('p_pct').textContent=pct.toFixed(1)+'%';
  const glow=$('jglow');glow.classList.remove('stopped','done');
  if(j.status==='running'){glow.textContent='RUNNING';glow.style.color='#8ab0ff';}
  else if(j.status==='done'){glow.textContent='DONE ✓';glow.classList.add('done');}
  else if(j.status==='stopped'){glow.textContent='STOPPED ■';glow.classList.add('stopped');}
  else{glow.textContent=j.status.toUpperCase();}
  const extra=$('p_extra_stats');
  if(['rewe','amazon','otto','paypal','douglas','psn','zalando_lounge','uber','picnic','flaschenpost','thalia','lotto24','temu','airbnb','eventim','tiktok_shop','shein','mcdonalds','aliexpress','snapchat','fashionette','garena','pubg','lime','check24','sixt','miles','freenow','takeaway','deliveroo','cooltra','booking','bahnbonus','hm','lidl'].includes(j.mode)){
    extra.style.display='grid';
    $('p_money').textContent=(j.money||0).toFixed(2)+'€';
    $('p_orders').textContent=j.orders_total||0;
    $('p_orders_lbl').textContent='Orders';
    $('p_2fa').textContent=j.with_2fa||0;
  } else if(j.mode==='payback'){
    extra.style.display='grid';
    $('p_money').textContent=(j.points||0)+' P';
    $('p_orders').textContent=j.orders_total||0;
    $('p_orders_lbl').textContent='Orders';$('p_2fa').textContent=j.with_2fa||0;
  } else {extra.style.display='none';}
  if(prevStatus&&prevStatus!==j.status){
    flipCard();
    if(j.status!=='running'){
      const modeName=MODE_NAMES[j.mode]||j.mode;
      if(j.status==='stopped')toast(`${modeName} #${jid} gestoppt ■`,'err');
      else toast(`${modeName} #${jid} ${j.status} · ${j.hits} hits`,'ok');
      if(NOTIFY&&Notification.permission==='granted'){new Notification(modeName+' #'+jid+' '+j.status,{body:`${j.hits} hits`});}
    }
  }
}
function openJob(jid){
  showView('v_check');CURRENT_JOB=jid;$('jobbox').style.display='';
  $('jid').textContent=jid;pollJob(jid);flipCard();
}
async function stopJob(){
  if(!CURRENT_JOB)return;
  if(!confirm('Job wirklich stoppen?'))return;
  const r=await api('/api/job/'+CURRENT_JOB+'/stop',{method:'POST'});
  if(r.ok){toast('Job gestoppt ■','err');await pollJob(CURRENT_JOB);}
}
async function dlHits(){
  if(!CURRENT_JOB)return;
  const r=await api('/api/my/hits');if(!r.ok)return;
  const lines=r.hits.map(h=>`${h.email}:${h.password}`).join('\n');
  downloadText(lines,'hits_'+CURRENT_JOB+'.txt');
}
async function dlAllHits(){
  const r=await api('/api/my/hits');if(!r.ok)return;
  const lines=r.hits.map(h=>`${h.mode} | ${h.email}:${h.password}`).join('\n');
  downloadText(lines,'all_hits.txt');
}
function downloadText(txt,name){
  const b=new Blob([txt],{type:'text/plain'});const u=URL.createObjectURL(b);
  const a=document.createElement('a');a.href=u;a.download=name;a.click();
  setTimeout(()=>URL.revokeObjectURL(u),1000);
}
async function sendHitsClean(){
  if(!CURRENT_JOB){ toast('Kein Job ausgewählt','err'); return; }
  toast('Sende clean an Telegram…');
  const r = await api('/api/job/'+CURRENT_JOB+'/send_telegram_clean',{method:'POST'});
  if(r.ok) toast(r.message||'Clean gesendet ✅','ok');
  else toast(r.message||r.error||'Fehler','err');
}

async function sendHitsTG(){
  if(!CURRENT_JOB){toast('Kein Job','err');return;}
  toast('Sende an Telegram…');
  const r=await api('/api/job/'+CURRENT_JOB+'/send_telegram',{method:'POST'});
  if(r.ok)toast(r.message||'Gesendet ✅','ok');else toast(r.message||r.error||'Fehler','err');
}
async function sendAllHitsClean(){
  toast('Sende clean an Telegram…');
  const r = await api('/api/my/hits/send_telegram_clean',{method:'POST'});
  if(r.ok) toast(r.message||'Clean gesendet ✅','ok');
  else toast(r.message||r.error||'Fehler','err');
}

async function sendAllHitsTG(){
  toast('Sende alle Hits…');
  const r=await api('/api/my/hits/send_telegram',{method:'POST'});
  if(r.ok)toast(r.message||'Gesendet ✅','ok');else toast(r.message||'Fehler','err');
}
async function loadMyBot(){
  const r=await api('/api/my/bot/info');if(!r.ok)return;
  const st=$('my_bot_status');updateBotPill(r.configured&&r.valid);
  if(!r.configured){
    st.innerHTML='<span class="badge b-warn">nicht gesetzt</span>';
    $('my_bot_masked').textContent='—';$('my_bot_name').textContent='—';$('my_bot_username').textContent='—';
  } else {
    st.innerHTML=r.valid?'<span class="badge b-ok">aktiv</span>':'<span class="badge b-bad">ungültig</span>';
    $('my_bot_masked').textContent=r.masked||'—';
    if(r.bot){$('my_bot_name').textContent=r.bot.first_name||'—';$('my_bot_username').textContent=r.bot.username?'@'+r.bot.username:'—';}
  }
  $('my_bot_target').textContent=ME?ME.tg_id:'—';
}
async function saveMyBot(){
  const t=$('my_bot_token').value.trim();
  if(!t){toast('Token eingeben','err');return;}
  toast('Prüfe Token…');
  const r=await api('/api/my/bot/set',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:t})});
  if(r.ok){toast('Token gespeichert ✅','ok');$('my_bot_token').value='';loadMyBot();}
  else toast(r.error||'Fehler','err');
}
async function clearMyBot(){
  if(!confirm('Bot-Token entfernen?'))return;
  const r=await api('/api/my/bot/clear',{method:'POST'});
  if(r.ok){toast('Entfernt');loadMyBot();}
}
async function testMyBot(){
  const r=await api('/api/my/bot/test',{method:'POST'});
  if(r.ok)toast('Test gesendet ✅','ok');else toast(r.error||'Fehler','err');
}
async function loadProxies(){
  const r=await api('/api/my/proxies');if(!r.ok)return;
  const gp=r.global_enabled;const p=$('p_proxy');
  const globalEl=$('proxy_global');
  if(globalEl)globalEl.innerHTML=gp?'<span class="badge b-ok">AN</span>':'<span class="badge b-offline">AUS</span>';
  const proxies=r.proxies||[];
  if(gp&&proxies.length){p.className='pill proxy';p.innerHTML='proxy <b>'+proxies.filter(x=>x.enabled).length+'</b>';}
  else{p.className='pill proxy off';p.innerHTML='proxy <b>—</b>';}
  const list=$('proxy_list');if(!list)return;
  if(!proxies.length){list.innerHTML='<div class="muted" style="padding:12px">Keine proxies</div>';return;}
  list.innerHTML=proxies.map(x=>`<div class="kv">
    <span class="mono" style="font-size:11px">${esc(x.masked)}</span>
    <span>${x.enabled?'<span class="badge b-ok">aktiv</span>':'<span class="badge b-offline">aus</span>'}
    <span class="muted" style="margin-left:8px;font-size:10px">fails: ${x.fail_count}</span>
    <button class="btn btn-x btn-sm" style="margin-left:8px" onclick="toggleProxy(${x.id},${x.enabled?0:1})">${x.enabled?'disable':'enable'}</button></span>
  </div>`).join('');
}
async function addProxies(){
  const raw=$('proxy_input').value.trim();
  if(!raw){toast('Keine proxies','err');return;}
  const r=await api('/api/my/proxies/add',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({proxies:raw})});
  if(r.ok){toast(`+${r.added} proxies`);$('proxy_input').value='';loadProxies();}
  else toast(r.error||'Fehler','err');
}
async function toggleProxy(id,enabled){
  const r=await api('/api/my/proxies/toggle',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id,enabled:!!enabled})});
  if(r.ok)loadProxies();
}
async function clearProxies(){
  if(!confirm('Alle proxies löschen?'))return;
  const r=await api('/api/my/proxies/clear',{method:'POST'});
  if(r.ok){toast('Entfernt');loadProxies();}
}
async function loadJobs(){
  const r=await api('/api/my/jobs');if(!r.ok)return;
  $('jobs_table').innerHTML=(r.jobs||[]).map(j=>`<tr>
    <td>${modeBadge(j.mode)} <span class="muted">#${j.id}</span></td>
    <td>${statusBadge(j.status)}</td><td>${j.checked}/${j.total}</td><td>${j.hits}</td><td>${fmt(j.cost)}</td>
    <td><button class="btn btn-x btn-sm" onclick="openJob(${j.id})">Open</button></td>
  </tr>`).join('')||'<tr><td colspan="6" class="empty">Keine Jobs</td></tr>';
}
function hitExtraCell(h){
  const ex=h.extra||{};const mode=h.mode;
  const total=Number(ex.total_eur||0).toFixed(2);
  if(mode==='rewe')return `<span class="badge b-user">${Number(ex.amount||0).toFixed(2)}€</span>`;
  if(mode==='payback')return `<span class="badge b-user">${ex.points||0} P</span> <span class="muted">${esc(ex.name||'')}</span>`;
  if(mode==='paypal')return `<span class="badge b-user">${total}€</span> <span class="muted">· ${ex.tx_count||0} tx</span>`;
  if(mode==='netflix')return `<span class="badge b-user">${esc(ex.plan||'?')}</span> <span class="muted">· ${ex.invoices||0}</span>`;
  if(mode==='zalando')return `<span class="muted">${ex.orders||0} orders</span>`;
  if(mode==='wolt'||mode==='lieferando')return `<span class="muted">${ex.orders||0} orders · ${(ex.payments||[]).join(', ')}</span>`;
  var payStatus = ex.payment_status || '';
  var payMethod = ex.payment_method || '';
  var payBadge = '';
  if(payStatus === 'gespeichert'){
    payBadge = '<span class="badge b-ok" style="margin-left:6px">\ud83d\udcb3 ' + (payMethod||'Payment') + ' \u2705</span>';
  } else if(payStatus === 'nicht gespeichert'){
    payBadge = '<span class="badge b-bad" style="margin-left:6px">\ud83d\udcb3 \u274c</span>';
  } else if(payStatus === 'gemischt'){
    payBadge = '<span class="badge b-warn" style="margin-left:6px">\ud83d\udcb3 gemischt</span>';
  }
  if(mode==='psn' || mode==='garena' || mode==='pubg'){
    var _g = ex.game_product || '';
    var _p = ex.payment_method || (ex.payments||[])[0] || '';
    var _pr = Number(ex.last_price || 0);
    var _tot = Number(ex.total_eur || 0);
    var _parts = [];
    if(_g) _parts.push('<span class="badge b-user">' + _g.substring(0,30) + '</span>');
    if(_p) _parts.push('<span class="muted">' + _p + '</span>');
    if(_pr > 0) _parts.push('<span class="badge b-ok">' + _pr.toFixed(2) + '\u20ac</span>');
    else if(_tot > 0) _parts.push('<span class="badge b-ok">' + _tot.toFixed(2) + '\u20ac</span>');
    if(_parts.length === 0) _parts.push('<span class="muted">Kauf erkannt</span>');
    return _parts.join(' ');
  }
  var lbl = getOrderLabel(mode);
  var count = ex.orders||ex.tx_count||ex.invoices||0;
  return `<span class="badge b-user">${total}\u20ac</span> <span class="muted">\u00b7 ${count} ${lbl.toLowerCase()} \u00b7 ${(ex.payments||[]).join(', ')||''}</span>${payBadge}`;
}
async function loadHits(){
  const m=$('hits_filter').value;
  const r=await api('/api/my/hits'+(m?('?mode='+m):''));if(!r.ok)return;
  const hits=r.hits||[];
  $('hits_count').textContent=hits.length+' Einträge';
  if(!hits.length){$('hits_table').innerHTML='<tr><td colspan="6" class="empty">Keine Hits</td></tr>';return;}
  $('hits_table').innerHTML=hits.map(h=>`<tr>
    <td>${modeBadge(h.mode)}</td><td class="mono">${esc(h.email)}</td>
    <td>${hitExtraCell(h)}</td><td>${h.has_2fa?'<span class="badge b-warn">2FA</span>':'—'}</td>
    <td>${aliveBadge(h.alive)}</td><td>${shortTime(h.created_at)}</td>
  </tr>`).join('');
}
async function loadCredits(){
  const r=await api('/api/my/credits');if(!r.ok)return;
  $('c_bal').textContent=fmt(r.balance);$('c_spent').textContent=fmt(r.spent);$('c_earned').textContent=fmt(r.balance+r.spent);
  $('tx_table').innerHTML=(r.transactions||[]).map(t=>`<tr>
    <td>${shortTime(t.created_at)}</td><td>${esc(t.kind)}</td>
    <td class="${t.amount>=0?'ok':'bad'}">${t.amount>=0?'+':''}${t.amount}</td>
    <td>${fmt(t.balance_after)}</td><td class="muted">${esc(t.note||'')}</td>
  </tr>`).join('')||'<tr><td colspan="5" class="empty">Keine Transaktionen</td></tr>';
}
async function loadShop(){
  const r=await api('/api/shop/packages');if(!r.ok)return;
  SHOP_PACKS=r.packages;ORDER_TTL_MIN=r.ttl_min||30;
  $('sh_rate').textContent=r.ltc_rate.toFixed(2)+'€';
  $('sh_packs').textContent=r.packages.length;$('sh_ttl').textContent=ORDER_TTL_MIN+'min';
  refreshLiveRate();
  const tierMap={p1m:'test',p5m:'starter',p10m:'basic',p20m:'pro',p50m:'bulk'};
  const iconMap={p1m:'◇',p5m:'◈',p10m:'◆',p20m:'✦',p50m:'★'};
  const hotMap={p20m:true};
  $('shop_grid').innerHTML=r.packages.map(p=>{
    const tier=tierMap[p.id]||'starter';
    const perCr=(p.eur/p.credits).toFixed(6);
    return `<div class="pack" data-tier="${tier}">
      ${hotMap[p.id]?'<div class="hot">Most Popular</div>':''}
      <div class="tier">${p.label}</div>
      <div class="icon">${iconMap[p.id]||'◈'}</div>
      <div class="label">${p.credits.toLocaleString('de-DE')} Credits</div>
      <div class="cr">${p.credits.toLocaleString('de-DE')}<small>cr</small></div>
      <div class="eur">${p.eur.toFixed(2)} €</div>
      <div class="ltc-amt">≈ ${p.ltc.toFixed(8)} LTC</div>
      <div class="percr">${perCr} € / Credit</div>
      <button class="btn-buy" onclick="buyPack('${p.id}')">Jetzt kaufen →</button>
    </div>`;
  }).join('');
  loadMineOrders();
}
async function refreshLiveRate(){
  try{
    const r=await api('/api/ltc/rate');if(!r.ok)return;
    if($('sh_rate'))$('sh_rate').textContent=r.rate.toFixed(2)+'€';
    const dot=$('sh_live_dot');
    if(dot){
      if(r.connected&&r.age_sec<30){dot.className='live-dot-on';dot.textContent='● LIVE';}
      else if(r.age_sec<300){dot.className='live-dot-warn';dot.textContent='● verzögert';}
      else{dot.className='live-dot-off';dot.textContent='● offline';}
    }
  }catch(e){}
}
async function buyPack(pkgId){
  const r=await api('/api/shop/buy',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({package_id:pkgId})});
  if(!r.ok){toast(r.error||'Fehler','err');return;}
  toast(`Bestellung #${r.order_id}`);
  openOrder(r.order_id);
}
async function openOrder(orderId){
  const r=await api('/api/shop/order/'+orderId);if(!r.ok){toast('Order nicht gefunden','err');return;}
  const o=r.order;
  CURRENT_ORDER={id:o.id,addr:o.ltc_address,amount:o.ltc_amount,status:o.status,expires:o.expires_at};
  const pkg=SHOP_PACKS.find(p=>p.id===o.package_id);
  $('ob_id').textContent=o.id;
  $('ob_pkg').textContent=pkg?pkg.label:o.package_id;
  $('ob_cr').textContent=o.credits.toLocaleString('de-DE')+' credits';
  $('ob_eur').textContent=o.eur.toFixed(2)+' €';
  $('ob_ltc').textContent=o.ltc_amount.toFixed(8)+' LTC';
  $('ob_status').textContent=o.status;$('ob_created').textContent=shortTime(o.created_at);
  $('ob_addr').textContent=o.ltc_address;
  $('ob_qr_amount').textContent=o.ltc_amount.toFixed(8)+' LTC';
  $('ob_qr').src='https://api.qrserver.com/v1/create-qr-code/?size=220x220&data='+encodeURIComponent('litecoin:'+o.ltc_address+'?amount='+o.ltc_amount.toFixed(8));
  const pill=$('ob_status_pill');pill.className='status-pill '+o.status;pill.textContent=o.status;
  $('step2').classList.toggle('active',o.status==='pending'||o.status==='paid');
  $('step3').classList.toggle('active',o.status==='paid');
  $('order_box').style.display='';tickCountdown();
}
async function pollOrder(){
  if(!CURRENT_ORDER)return;
  const r=await api('/api/shop/order/'+CURRENT_ORDER.id);if(!r.ok)return;
  const o=r.order;
  if(o.status!==$('ob_status').textContent){
    openOrder(o.id);
    if(o.status==='paid'){toast('✅ Zahlung erkannt! +'+o.credits,'ok');loadMineOrders();loadOverview();}
    if(o.status==='cancelled'){toast('Abgelaufen','err');loadMineOrders();}
  }
}
async function checkOrder(){
  if(!CURRENT_ORDER)return;
  toast('Prüfe on-chain…');
  const r=await api('/api/shop/order/'+CURRENT_ORDER.id+'/check',{method:'POST'});
  if(r.ok&&r.paid){toast('Zahlung gefunden ✅','ok');openOrder(CURRENT_ORDER.id);loadMineOrders();loadOverview();}
  else toast(r.message||'Noch keine Zahlung','err');
}
async function cancelOrder(){
  if(!CURRENT_ORDER)return;
  if(!confirm('Bestellung abbrechen?'))return;
  const r=await api('/api/shop/order/'+CURRENT_ORDER.id+'/cancel',{method:'POST'});
  if(r.ok){toast('Storniert');$('order_box').style.display='none';CURRENT_ORDER=null;loadMineOrders();}
}
function copyAddr(){if(!CURRENT_ORDER)return;navigator.clipboard.writeText(CURRENT_ORDER.addr);toast('Adresse kopiert');}
function copyAmount(){if(!CURRENT_ORDER)return;navigator.clipboard.writeText(CURRENT_ORDER.amount.toFixed(8));toast('Betrag kopiert');}
function openExplorer(){if(!CURRENT_ORDER)return;window.open('https://blockchair.com/litecoin/address/'+CURRENT_ORDER.addr,'_blank');}
async function loadMineOrders(){
  const r=await api('/api/shop/my');if(!r.ok)return;
  const orders=r.orders||[];
  const html=orders.length?orders.map(o=>`<tr>
    <td>#${o.id}</td><td>${esc(o.package_id)}</td>
    <td>${o.credits.toLocaleString('de-DE')}</td><td>${o.eur.toFixed(2)} €</td>
    <td class="mono">${o.ltc_amount.toFixed(8)}</td><td>${statusBadge(o.status)}</td>
    <td>${shortTime(o.created_at)}</td>
    <td><button class="btn btn-x btn-sm" onclick="openOrder(${o.id})">Open</button></td>
  </tr>`).join(''):'<tr><td colspan="8" class="empty">Keine Bestellungen</td></tr>';
  $('shop_orders_mine').innerHTML=html;
  $('orders_table').innerHTML=html;
}
async function loadSubPlans(){
  const r=await api('/api/subscriptions/plans');if(!r.ok)return;
  SUB_PLANS=r.plans;$('sub_count').textContent=r.plans.length;
  $('subs_grid').innerHTML=r.plans.map(p=>`
    <div class="pack" data-tier="basic">
      <div class="tier">${esc(p.label)}</div>
      <div class="icon">∞</div>
      <div class="label">${p.credits_per_month.toLocaleString('de-DE')} Credits / Monat</div>
      <div class="cr">${p.price_eur.toFixed(0)}<small>€/mo</small></div>
      <div class="eur">${p.price_eur.toFixed(2)} € / Monat</div>
      <div class="ltc-amt">≈ ${p.price_ltc.toFixed(8)} LTC</div>
      <div class="percr">${esc(p.description)}</div>
      <button class="btn-buy" onclick="startSub('${p.id}')">Abo starten →</button>
    </div>
  `).join('');
}
async function loadMySubs(){
  const r=await api('/api/subscriptions/mine');if(!r.ok)return;
  MY_SUBS=r.subscriptions||[];
  $('my_sub_count').textContent=MY_SUBS.length+' Einträge';
  if(!MY_SUBS.length){$('my_subs_table').innerHTML='<tr><td colspan="7" class="empty">Kein Abo aktiv</td></tr>';return;}
  $('my_subs_table').innerHTML=MY_SUBS.map(s=>`<tr>
    <td>#${s.id}</td><td>${esc(s.plan_id)}</td>
    <td>${s.credits_per_month.toLocaleString('de-DE')}</td><td>${s.price_eur.toFixed(2)} €</td>
    <td>${statusBadge(s.status)}</td>
    <td>${s.expires_at?s.expires_at.substring(0,10):'-'}</td>
    <td>
      <button class="btn btn-x btn-sm" onclick="openSubOrder(${s.id})">Open</button>
      ${s.status==='active'&&s.auto_renew?`<button class="btn btn-r btn-sm" onclick="cancelSub(${s.id})">Cancel</button>`:''}
    </td>
  </tr>`).join('');
}
async function loadSubStatus(){
  const r=await api('/api/subscriptions/mine');if(!r.ok)return;
  const pill=$('p_sub');
  if(r.has_active){
    const active=(r.subscriptions||[]).find(s=>s.status==='active');
    pill.style.display='';
    pill.innerHTML=`abo <b>${active?active.plan_id.replace('sub_',''):'✓'}</b>`;
  } else pill.style.display='none';
}
async function startSub(planId){
  const r=await api('/api/subscriptions/start',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({plan_id:planId})});
  if(!r.ok){toast(r.error||'Fehler','err');return;}
  toast(`Abo #${r.sub_id} erstellt`);
  openSubOrder(r.sub_id);
}
async function openSubOrder(subId){
  const r=await api('/api/subscriptions/'+subId);if(!r.ok){toast('Abo nicht gefunden','err');return;}
  const s=r.subscription;CURRENT_SUB=s;
  $('so_id').textContent=s.id;$('so_plan').textContent=s.plan_id;
  $('so_cr').textContent=s.credits_per_month.toLocaleString('de-DE');
  $('so_eur').textContent=s.price_eur.toFixed(2)+' €';
  $('so_ltc').textContent=s.price_ltc.toFixed(8)+' LTC';
  $('so_status').textContent=s.status;
  $('so_expires').textContent=s.expires_at?s.expires_at.substring(0,10):'-';
  $('so_addr').textContent=s.ltc_address;
  $('so_qr_amount').textContent=s.price_ltc.toFixed(8)+' LTC';
  $('so_qr').src='https://api.qrserver.com/v1/create-qr-code/?size=220x220&data='+encodeURIComponent('litecoin:'+s.ltc_address+'?amount='+s.price_ltc.toFixed(8));
  const pill=$('so_status_pill');pill.className='status-pill '+(s.status==='active'?'paid':'pending');pill.textContent=s.status;
  $('sub_order_box').style.display='';
}
async function pollSub(){
  if(!CURRENT_SUB)return;
  const r=await api('/api/subscriptions/'+CURRENT_SUB.id);if(!r.ok)return;
  const s=r.subscription;
  if(s.status!==$('so_status').textContent){
    openSubOrder(s.id);
    if(s.status==='active'){toast('✅ Abo aktiv! +'+s.credits_per_month,'ok');loadMySubs();loadOverview();}
  }
}
async function checkSub(){
  if(!CURRENT_SUB)return;
  toast('Prüfe on-chain…');
  const r=await api('/api/subscriptions/'+CURRENT_SUB.id+'/check',{method:'POST'});
  if(r.ok&&r.active){toast('Abo aktiviert ✅','ok');openSubOrder(CURRENT_SUB.id);loadMySubs();loadOverview();}
  else toast(r.message||'Noch keine Zahlung','err');
}
async function cancelSub(subId){
  if(!confirm('Auto-Renew aus?'))return;
  const r=await api('/api/subscriptions/'+subId+'/cancel',{method:'POST'});
  if(r.ok){toast('Auto-Renew deaktiviert');loadMySubs();}
}
function closeSubOrder(){$('sub_order_box').style.display='none';CURRENT_SUB=null;}
function copySubAddr(){if(!CURRENT_SUB)return;navigator.clipboard.writeText(CURRENT_SUB.ltc_address);toast('Adresse kopiert');}
function copySubAmount(){if(!CURRENT_SUB)return;navigator.clipboard.writeText(CURRENT_SUB.price_ltc.toFixed(8));toast('Betrag kopiert');}
async function loadAllSubs(){
  const r=await api('/api/admin/subscriptions');if(!r.ok)return;
  $('all_subs_table').innerHTML=(r.subscriptions||[]).map(s=>`
    <tr>
      <td>#${s.id}</td><td>${esc(s.display_name||s.username||s.tg_id)}</td>
      <td>${esc(s.plan_id)}</td><td>${s.credits_per_month.toLocaleString('de-DE')}</td>
      <td>${s.price_eur.toFixed(2)} €</td><td>${statusBadge(s.status)}</td>
      <td>${s.auto_renew?'✓':'—'}</td>
      <td>${s.expires_at?s.expires_at.substring(0,10):'-'}</td>
      <td>${s.status!=='active'?`<button class="btn btn-g btn-sm" onclick="activateSub(${s.id})">✓ Aktiv</button>`:''}</td>
    </tr>
  `).join('')||'<tr><td colspan="9" class="empty">Keine Abos</td></tr>';
}
async function activateSub(sid){
  if(!confirm('Abo #'+sid+' manuell aktivieren?'))return;
  const r=await api('/api/admin/subscriptions/'+sid+'/activate',{method:'POST'});
  if(r.ok){toast('Aktiviert');loadAllSubs();}
}
async function loadOnline(){
  const r=await api('/api/admin/online');if(!r.ok)return;
  $('online_table').innerHTML=(r.sessions||[]).map(s=>`<tr>
    <td><span class="badge b-online">online</span></td>
    <td>${esc(s.display_name||s.username||'-')}</td>
    <td class="mono">${s.tg_id||'-'}</td><td>${esc(s.username||'-')}</td>
    <td><span class="badge b-${s.role}">${s.role}</span></td><td>${s.hits_count||0}</td>
    <td>${timeAgo(s.last_ping)}</td><td class="mono">${esc(s.ip||'-')}</td>
  </tr>`).join('')||'<tr><td colspan="8" class="empty">Niemand online</td></tr>';
}
async function loadKnown(){
  const r=await api('/api/admin/online');if(!r.ok)return;
  $('known_table').innerHTML=(r.known||[]).map(u=>`<tr>
    <td>${u.is_online?'<span class="badge b-online">online</span>':'<span class="badge b-offline">offline</span>'}</td>
    <td>${esc(u.display_name||u.username||'-')}</td><td class="mono">${u.tg_id}</td>
    <td><span class="badge b-${u.role}">${u.role}</span></td>
    <td>${u.jobs_count||0}</td><td>${u.hits_count||0}</td>
    <td>${fmt(u.balance)}</td><td>${timeAgo(u.last_seen)}</td>
  </tr>`).join('')||'<tr><td colspan="8" class="empty">Keine Nutzer</td></tr>';
}
async function loadUsers(){
  const r=await api('/api/admin/users');if(!r.ok)return;
  $('users_table').innerHTML=(r.users||[]).map(u=>`<tr>
    <td>${u.id}</td><td>${esc(u.display_name||u.username||'-')}</td>
    <td class="mono">${u.tg_id}</td><td><span class="badge b-${u.role}">${u.role}</span></td>
    <td>${fmt(u.balance)}</td><td>${u.total_hits}</td>
    <td>${u.bot_token?'<span class="badge b-ok">aktiv</span>':'<span class="badge b-offline">—</span>'}</td>
    <td>${u.banned?'<span class="badge b-bad">banned</span>':'<span class="badge b-ok">ok</span>'}</td>
    <td>
      <button class="btn btn-x btn-sm" onclick="quickGift(${u.tg_id})">+Cr</button>
      <button class="btn btn-r btn-sm" onclick="banUser(${u.tg_id},${u.banned?0:1})">${u.banned?'unban':'ban'}</button>
    </td>
  </tr>`).join('')||'<tr><td colspan="9" class="empty">Keine Nutzer</td></tr>';
}
async function gift(){
  const tg=parseInt($('g_tg').value),amt=parseFloat($('g_amt').value);
  if(!tg||!amt){toast('TG-ID und Betrag nötig','err');return;}
  const r=await api('/api/admin/gift',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({tg_id:tg,amount:amt,note:$('g_note').value})});
  if(r.ok){toast('Gesendet');loadUsers();}else toast(r.error||'Fehler','err');
}
function quickGift(tg){$('g_tg').value=tg;$('g_amt').focus();showView('v_users');}
async function setRole(){
  const tg=parseInt($('r_tg').value),role=$('r_role').value;
  if(!tg){toast('TG-ID nötig','err');return;}
  const r=await api('/api/admin/role',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({tg_id:tg,role})});
  if(r.ok){toast('Rolle gesetzt');loadUsers();}else toast(r.error||'Fehler','err');
}
async function banUser(tg,b){
  const r=await api('/api/admin/ban',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({tg_id:tg,banned:b})});
  if(r.ok){toast('OK');loadUsers();}
}
async function loadAllJobs(){
  const r=await api('/api/admin/alljobs');if(!r.ok)return;
  $('all_jobs').innerHTML=(r.jobs||[]).map(j=>`<tr>
    <td>${modeBadge(j.mode)} <span class="muted">#${j.id}</span></td>
    <td>${esc(j.display_name||j.username||j.tg_id)}</td>
    <td>${statusBadge(j.status)}</td><td>${j.checked}/${j.total}</td><td>${j.hits}</td>
    <td><button class="btn btn-x btn-sm" onclick="openJob(${j.id})">Open</button></td>
  </tr>`).join('')||'<tr><td colspan="6" class="empty">Keine Jobs</td></tr>';
}
async function loadShopOrders(){
  const st=$('so_filter').value;
  const r=await api('/api/admin/shop/orders'+(st?('?status='+st):''));if(!r.ok)return;
  $('shop_orders_table').innerHTML=(r.orders||[]).map(o=>`<tr>
    <td>#${o.id}</td><td>${esc(o.display_name||o.username||o.tg_id)}</td>
    <td>${esc(o.package_id)}</td><td>${o.credits.toLocaleString('de-DE')}</td>
    <td>${o.eur.toFixed(2)} €</td><td class="mono">${o.ltc_amount.toFixed(8)}</td>
    <td>${statusBadge(o.status)}</td>
    <td class="mono">${esc((o.tx_hash||'').substring(0,16))}</td>
    <td>${shortTime(o.created_at)}</td>
    <td>${o.status==='pending'?`<button class="btn btn-g btn-sm" onclick="markPaid(${o.id})">✓ Paid</button>`:''}</td>
  </tr>`).join('')||'<tr><td colspan="10" class="empty">Keine Orders</td></tr>';
}
async function markPaid(oid){
  if(!confirm('Order #'+oid+' als bezahlt markieren?'))return;
  const r=await api('/api/admin/shop/order/'+oid+'/mark',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({})});
  if(r.ok){toast('Order markiert');loadShopOrders();}
}
async function loadLog(){
  const r=await api('/api/admin/log');if(!r.ok)return;
  $('log_table').innerHTML=(r.log||[]).map(l=>`<tr>
    <td>${shortTime(l.created_at)}</td><td>${l.tg_id||'-'}</td>
    <td>${esc(l.kind)}</td><td class="muted">${esc(l.detail||'')}</td>
    <td class="mono">${esc(l.ip||'-')}</td>
  </tr>`).join('')||'<tr><td colspan="5" class="empty">Kein Log</td></tr>';
}
async function loadLoginBot(){
  const r=await api('/api/admin/login_bot/info');if(!r.ok)return;
  const st=$('login_bot_status');
  if(!r.configured){
    st.innerHTML='<span class="badge b-warn">nicht gesetzt</span>';
    $('login_bot_masked').textContent='—';$('login_bot_name').textContent='—';
    $('login_bot_username').textContent='—';$('login_bot_link').textContent='—';
    return;
  }
  st.innerHTML=r.valid?'<span class="badge b-ok">aktiv</span>':'<span class="badge b-bad">ungültig</span>';
  $('login_bot_masked').textContent=r.masked||'—';
  if(r.bot){
    const un=r.bot.username||'';
    $('login_bot_name').textContent=r.bot.first_name||'—';
    $('login_bot_username').textContent=un?'@'+un:'—';
    $('login_bot_link').textContent=un?'https://t.me/'+un:'—';
  }
}
async function saveLoginBot(){
  const t=$('login_bot_token').value.trim();
  if(!t){toast('Token eingeben','err');return;}
  const r=await api('/api/admin/login_bot/set',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:t})});
  if(r.ok){toast('Login-Bot gespeichert ✅');$('login_bot_token').value='';loadLoginBot();}
  else toast(r.error||'Fehler','err');
}
async function testLoginBot(){
  const r=await api('/api/admin/login_bot/test',{method:'POST'});
  if(r.ok)toast('Test gesendet ✅','ok');else toast(r.error||'Fehler','err');
}
async function loadOwnerPwStatus(){
  const r=await api('/api/admin/owner_password/status');if(!r.ok)return;
  $('owner_pw_status').innerHTML=r.set?'<span class="badge b-ok">aktiv</span>':'<span class="badge b-warn">nicht gesetzt</span>';
}
async function changeOwnerPw(){
  const oldPw=$('owner_pw_old').value;const newPw=$('owner_pw_new').value;
  if(!newPw||newPw.length<6){toast('Neues Passwort zu kurz','err');return;}
  const r=await api('/api/admin/owner_password',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({old:oldPw,new:newPw})});
  if(r.ok){toast('Passwort geändert ✅');$('owner_pw_old').value='';$('owner_pw_new').value='';loadOwnerPwStatus();}
  else toast(r.error||'Fehler','err');
}
async function loadSettings(){
  const r=await api('/api/admin/settings');if(!r.ok)return;
  $('set_owner').textContent=r.settings.owner_tg;
  $('set_window').textContent=r.settings.online_window+'s';
  $('set_rate').textContent=r.settings.credits_per_1000;
  $('set_threads').textContent=r.settings.threads;
  $('set_ltc').textContent=r.settings.ltc_address;
  if($('set_ltc_live'))$('set_ltc_live').innerHTML='<b style="color:var(--ok)">1 LTC = '+(r.settings.ltc_rate||0).toFixed(2)+' €</b>';
  $('set_watcher').textContent='alle '+r.settings.ltc_watcher_interval+'s';
  if($('set_ttl'))$('set_ttl').innerHTML='<b style="color:var(--warn)">'+(r.settings.shop_order_ttl_min||30)+' Minuten</b>';
  if($('tog_proxy_global'))$('tog_proxy_global').checked=!!r.settings.proxy_enabled;
  try{
    const p=await api('/api/admin/ping_settings');
    if(p.ok){
      if($('tog_owner_ping'))$('tog_owner_ping').checked=p.settings.ping_owner_on_sale;
      if($('tog_user_ping'))$('tog_user_ping').checked=p.settings.ping_user_on_sale;
    }
  }catch(e){}
  loadLoginBot();loadOwnerPwStatus();
}
$('set_auto')?.addEventListener('change',e=>AUTO_REFRESH=e.target.checked);
$('set_notify')?.addEventListener('change',e=>{
  NOTIFY=e.target.checked;
  if(NOTIFY&&Notification.permission!=='granted')Notification.requestPermission();
});
$('tog_owner_ping')?.addEventListener('change',async e=>{
  await api('/api/admin/ping_settings',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ping_owner_on_sale:e.target.checked})});
  toast('Owner-Ping '+(e.target.checked?'aktiv':'aus'));
});
$('tog_user_ping')?.addEventListener('change',async e=>{
  await api('/api/admin/ping_settings',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ping_user_on_sale:e.target.checked})});
  toast('User-Ping '+(e.target.checked?'aktiv':'aus'));
});
$('tog_proxy_global')?.addEventListener('change',async e=>{
  const r=await api('/api/admin/proxy_toggle',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({enabled:e.target.checked})});
  if(r.ok)toast('Proxy-Mode '+(e.target.checked?'AN':'AUS'));else toast('Fehler','err');
});

async function loadApiKeys(){
  const r=await api('/api/v1/keys');
  if(!r.ok){$('apikeys_table').innerHTML='<tr><td colspan="7" class="empty">Fehler beim Laden</td></tr>';return;}
  const keys=r.keys||[];
  if(!keys.length){$('apikeys_table').innerHTML='<tr><td colspan="7" class="empty">Noch keine Keys</td></tr>';return;}
  $('apikeys_table').innerHTML=keys.map(k=>`<tr>
    <td class="mono">${esc(k.key_prefix)}…</td>
    <td>${esc(k.label||'—')}</td>
    <td>${k.rate_limit_per_min}/min</td>
    <td>${k.total_calls||0}</td>
    <td>${k.last_used?shortTime(k.last_used):'—'}</td>
    <td>${k.enabled?'<span class="badge b-ok">aktiv</span>':'<span class="badge b-bad">revoked</span>'}</td>
    <td>
      ${k.enabled?`<button class="btn btn-x btn-sm" onclick="revokeKey(${k.id})">revoke</button>`:''}
      <button class="btn btn-r btn-sm" onclick="deleteKey(${k.id})">✕</button>
    </td>
  </tr>`).join('');
}
async function createApiKey(){
  const label=$('new_key_label').value.trim();
  const rl=parseInt($('new_key_rl').value)||60;
  const r=await api('/api/v1/keys',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({label:label, rate_limit_per_min:rl})});
  if(!r.ok){toast(r.error||'Fehler','err');return;}
  $('new_key_label').value='';
  const k=r.key;
  $('new_key_box').style.display='';
  $('new_key_value').textContent=k.raw;
  toast('Key erstellt — jetzt kopieren!');
  loadApiKeys();
}
async function revokeKey(id){
  if(!confirm('Key deaktivieren?'))return;
  const r=await api('/api/v1/keys/'+id+'/revoke',{method:'POST'});
  if(r.ok){toast('Key deaktiviert');loadApiKeys();}
}
async function deleteKey(id){
  if(!confirm('Key wirklich löschen?'))return;
  const r=await api('/api/v1/keys/'+id,{method:'DELETE'});
  if(r.ok){toast('Key gelöscht');loadApiKeys();}
}
function copyNewKey(){
  const v=$('new_key_value').textContent;
  if(!v)return;
  navigator.clipboard.writeText(v);
  toast('Key kopiert');
}
function hideNewKey(){ $('new_key_box').style.display='none'; }

// Particles generieren
(function(){
  const c=document.getElementById('particles');if(!c)return;
  for(let i=0;i<30;i++){
    const p=document.createElement('div');
    p.className='particle';
    p.style.left=Math.random()*100+'%';
    p.style.animationDuration=(10+Math.random()*12)+'s';
    p.style.animationDelay=(-Math.random()*18)+'s';
    p.style.opacity=0.2+Math.random()*0.6;
    if(Math.random()>0.7){p.style.background='#a05cff';p.style.boxShadow='0 0 8px #a05cff';}
    else if(Math.random()>0.5){p.style.background='#00e5ff';p.style.boxShadow='0 0 8px #00e5ff';}
    c.appendChild(p);
  }
})();


// ============ ORDER LABELS ============
var ORDER_LABELS = {
  payback:"Punkte", lieferando:"Bestellungen", rewe:"Bonus",
  zalando:"Bestellungen", zalando_lounge:"Bestellungen", wolt:"Bestellungen",
  amazon:"Bestellungen", otto:"Bestellungen", paypal:"Transaktionen",
  netflix:"Rechnungen", douglas:"Bestellungen", psn:"Kaeufe",
  emmy:"Fahrten", uber:"Fahrten", picnic:"Bestellungen",
  flaschenpost:"Bestellungen", thalia:"Bestellungen", lotto24:"Tickets",
  temu:"Bestellungen", airbnb:"Buchungen", eventim:"Tickets",
  tiktok_shop:"Bestellungen", shein:"Bestellungen", mcdonalds:"Bestellungen",
  aliexpress:"Bestellungen", snapchat:"Logins", fashionette:"Bestellungen",
  garena:"Kaeufe", pubg:"Kaeufe", lime:"Fahrten",
  check24:"Vergleiche", sixt:"Mietwagen", miles:"Fahrten",
  freenow:"Fahrten", takeaway:"Bestellungen", deliveroo:"Bestellungen",
  cooltra:"Fahrten", booking:"Buchungen", bahnbonus:"Punkte",
  hm:"Bestellungen", lidl:"Bestellungen", peek_cloppenburg:"Bestellungen",
  breuninger:"Bestellungen", mediamarkt:"Bestellungen", saturn:"Bestellungen",
  disneyplus:"Rechnungen", spotify:"Rechnungen", hellofresh:"Boxen",
  aboutyou:"Bestellungen", burgerking:"Bestellungen"
};

function getOrderLabel(mode){
  return ORDER_LABELS[mode] || "Orders";
}

init();
</script>

<script src="/static/checker_design.js"></script>
</body></html>"""
