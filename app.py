"""
Digital Resume — Andrea Milaneschi
Analista dati & Controllo di gestione.
Costruito con Streamlit. Dati reali dal CV; grafico "assaggio" con dati illustrativi.
"""

import base64
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

ASSETS = Path(__file__).parent / 'assets'


@st.cache_data(show_spinner=False)
def shot(nome):
    """Anteprima della demo come data URI. Stringa vuota se il file non c'e'."""
    p = ASSETS / f'{nome}.jpg'
    if not p.exists():
        return ''
    return 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode()


def preview(nome, url, alt):
    """Blocco anteprima cliccabile da inserire in cima a una card."""
    src = shot(nome)
    if not src:
        return ''
    return (f'<a class="shot" href="{url}" target="_blank" rel="noopener">'
            f'<img src="{src}" alt="{alt}" loading="lazy">'
            f'<span class="shot-cta">Apri la demo &nbsp;&rarr;</span></a>')

st.set_page_config(page_title='Andrea Milaneschi — Analista dati & Controllo di gestione',
                   page_icon='📊', layout='wide')

BLU = '#345995'
ARANCIO = '#F46036'
NAVY = '#102A43'

st.markdown('''
<style>
.block-container {padding-top: 1.2rem; max-width: 1120px;}
.hero {background: linear-gradient(135deg, #102A43 0%, #243B53 100%); color: white; border-radius: 22px;
       padding: 34px 40px; margin-bottom: 20px; box-shadow: 0 8px 22px rgba(16,42,67,0.18);}
.hero h1 {margin: 0; font-size: 2.4rem; font-weight: 800; color: white; letter-spacing: -0.5px;}
.hero .role {color: #F46036; font-weight: 700; font-size: 1.15rem; margin-top: 6px; letter-spacing: 0.3px;}
.hero .head {color: #fff; font-size: 1.35rem; font-weight: 700; margin-top: 16px;}
.hero .pitch {color: #D9E2EC; font-size: 1.02rem; margin-top: 10px; max-width: 780px; line-height: 1.55;}
.hero .contacts {color: #9FB3C8; font-size: 0.92rem; margin-top: 18px;}
.hero .contacts a {color: #D9E2EC; text-decoration: none;}
.stat {background: #FFFFFF; border: 1px solid #E6EAF0; border-radius: 14px; padding: 16px 14px;
       text-align: center; box-shadow: 0 2px 8px rgba(20,35,60,0.04); height: 100%;}
.stat .n {font-size: 1.75rem; font-weight: 800; color: #345995; line-height: 1.1;}
.stat .l {font-size: 0.8rem; color: #607080; margin-top: 6px; line-height: 1.3;}
.section-h {font-size: 1.35rem; font-weight: 800; color: #102A43; margin: 30px 0 6px 0;
            border-bottom: 3px solid #F46036; padding-bottom: 8px; display: inline-block;}
.area {background: #F7F9FC; border-radius: 14px; padding: 18px 20px; height: 100%;
       border-top: 3px solid #345995;}
.area h4 {margin: 0 0 8px 0; color: #102A43; font-size: 1.02rem;}
.area p {margin: 0; color: #486581; font-size: 0.9rem; line-height: 1.5;}
.card {border-radius: 16px; padding: 18px 20px; border: 1px solid #E6EAF0; background: #FFFFFF;
       margin-bottom: 12px; box-shadow: 0 2px 8px rgba(20,35,60,0.04); height: 100%;}
.card h4 {margin: 0 0 8px 0; color: #172033; font-size: 1.05rem;}
.shot {display:block; position:relative; margin:-4px 0 14px 0; border-radius:11px;
       overflow:hidden; border:1px solid #E1E7EF; background:#F7F9FC; line-height:0;
       text-decoration:none; box-shadow:0 1px 4px rgba(20,35,60,0.05);}
.shot img {width:100%; height:auto; display:block; transition:transform .35s ease;}
.shot:hover img {transform:scale(1.035);}
.shot-cta {position:absolute; left:0; right:0; bottom:0; padding:16px 12px 8px;
           font-size:.78rem; font-weight:800; letter-spacing:.03em; color:#FFFFFF;
           line-height:1.2; text-align:right; opacity:0; transition:opacity .25s ease;
           background:linear-gradient(to top, rgba(16,42,67,.88), rgba(16,42,67,0));}
.shot:hover .shot-cta, .shot:focus-visible .shot-cta {opacity:1;}
.shot:focus-visible {outline:3px solid #F46036; outline-offset:2px;}
.card .problema {color: #607080; font-size: 0.9rem; margin-bottom: 6px;}
.card .soluzione {color: #334E68; font-size: 0.93rem; margin-bottom: 8px; line-height: 1.5;}
.card .stack {color: #345995; font-size: 0.83rem; font-weight: 600;}
.badge {background: #E8F5E9; color: #1B5E20; padding: 3px 10px; border-radius: 999px;
        font-weight: 700; font-size: 0.72rem; margin-left: 6px; white-space: nowrap;}
.badge-demo {background: #E3F2FD; color: #0D47A1;}
.badge-side {background: #F3E5F5; color: #6A1B9A;}
.exp {border-left: 3px solid #345995; padding: 2px 0 2px 18px; margin-bottom: 16px;}
.exp h4 {margin: 0; color: #172033; font-size: 1.02rem;}
.exp .meta {color: #F46036; font-weight: 600; font-size: 0.9rem;}
.exp .range {color: #829AB1; font-size: 0.84rem; margin-bottom: 6px;}
.exp ul {margin: 6px 0 0 0; padding-left: 18px; color: #486581; font-size: 0.92rem; line-height: 1.5;}
.exp li {margin-bottom: 3px;}
.pill {display: inline-block; background: #EEF2F7; color: #334E68; border-radius: 999px;
       padding: 5px 12px; margin: 3px 4px 3px 0; font-size: 0.85rem;}
.small-note {color: #607080; font-size: 0.9rem;}
.pub {background: #F7F9FC; border-left: 3px solid #B0BEC5; padding: 4px 0 4px 14px; margin-bottom: 8px;
      color: #486581; font-size: 0.9rem;}
</style>
''', unsafe_allow_html=True)

# ---------------------------------------------------------------
# Hero
# ---------------------------------------------------------------
st.markdown('''
<div class="hero">
  <h1>Andrea Milaneschi</h1>
  <div class="role">Analista dati · Controllo di gestione</div>
  <div class="head">Trasformo i dati aziendali in decisioni.</div>
  <div class="pitch">Responsabile di laboratorio in un'azienda manifatturiera della filiera del lusso.
  Accanto al ruolo tecnico, di mia iniziativa, ho costruito e gestisco il sistema di reporting dell'azienda —
  KPI, marginalità per commessa, preventivazione, analisi degli scostamenti — su oltre 180.000 righe di dati
  gestionali. Sto completando il Master in Controllo di Gestione della 24ORE Business School.
  È il mestiere che voglio fare a tempo pieno.</div>
  <div class="contacts">📍 Terranuova Bracciolini (AR) — collegato ad Arezzo e Firenze &nbsp;·&nbsp;
  📧 <a href="mailto:andreamilaneschi95@gmail.com">andreamilaneschi95@gmail.com</a> &nbsp;·&nbsp;
  🔗 <a href="https://github.com/andrea-milaneschi">github.com/andrea-milaneschi</a></div>
</div>
''', unsafe_allow_html=True)

# ---------------------------------------------------------------
# Stat tiles
# ---------------------------------------------------------------
stats = [
    ('5 anni', 'nella filiera manifatturiera'),
    ('180.000+', 'righe analizzate ogni periodo'),
    ('Master 2026', 'Controllo di Gestione, 24ORE'),
    ('3', 'pubblicazioni scientifiche peer-reviewed'),
]
cols = st.columns(len(stats))
for c, (n, l) in zip(cols, stats):
    c.markdown(f'<div class="stat"><div class="n">{n}</div><div class="l">{l}</div></div>', unsafe_allow_html=True)

# ---------------------------------------------------------------
# In sintesi
# ---------------------------------------------------------------
st.markdown('<div class="section-h">In sintesi</div>', unsafe_allow_html=True)
st.markdown('''
Sono partito dal laboratorio e mi sono costruito, da autodidatta e sul campo, il mestiere del controllo di gestione.
Non aspetto che i dati siano puliti e pronti: **estraggo dal gestionale, esploro lo schema, scrivo le query,
costruisco l'analisi**. Il risultato non è un report che nessuno legge, ma strumenti in uso quotidiano che
guidano quotazioni e decisioni della direzione: **il report mensile alla direzione arrivava nella seconda
settimana del mese, oggi è sul tavolo in due o tre giorni lavorativi**. Il Master 24ORE mi sta dando la
struttura formale — budget, forecast, principi contabili OIC e IAS/IFRS — a un percorso che avevo già
iniziato dai numeri veri.
''')

# ---------------------------------------------------------------
# Cosa so fare
# ---------------------------------------------------------------
st.markdown('<div class="section-h">Cosa so fare</div>', unsafe_allow_html=True)
a1, a2, a3, a4 = st.columns(4)
with a1:
    st.markdown('''<div class="area"><h4>📉 Controllo economico</h4>
    <p>Costi, marginalità e redditività di commessa. Contabilità analitica industriale,
    preventivazione e costi standard, analisi degli scostamenti.</p></div>''', unsafe_allow_html=True)
with a2:
    st.markdown('''<div class="area"><h4>📊 Reporting & KPI</h4>
    <p>Progettazione e gestione di sistemi di reporting: indicatori di performance,
    dashboard su estrazioni gestionali, report periodici per la direzione.</p></div>''', unsafe_allow_html=True)
with a3:
    st.markdown('''<div class="area"><h4>🎯 Budget & forecast</h4>
    <p>Budget di funzione e monitoraggio degli scostamenti rispetto ai valori approvati.
    Forecast e principi contabili (OIC, IAS/IFRS) nell'ambito del Master.</p></div>''', unsafe_allow_html=True)
with a4:
    st.markdown('''<div class="area"><h4>🛠️ Dati & strumenti</h4>
    <p>Excel avanzato, SQL, Python + Streamlit. Estrazione ed esplorazione di database,
    quadratura dati tra funzioni, strumenti costruiti con l'AI.</p></div>''', unsafe_allow_html=True)

# ---------------------------------------------------------------
# Laboratorio, qualità & ricerca
# ---------------------------------------------------------------
st.markdown('<div class="section-h">Laboratorio, qualità & ricerca</div>', unsafe_allow_html=True)
st.markdown('<p class="small-note">Il controllo di gestione è dove voglio andare, ma nasco tecnico. È la base che '
            'uso ogni giorno per capire cosa c\'è davvero dietro i numeri di una commessa.</p>',
            unsafe_allow_html=True)
b1, b2, b3 = st.columns(3)
with b1:
    st.markdown('''<div class="area"><h4>🔬 Laboratorio & R&S</h4>
    <p>Guido il laboratorio controllo qualità e R&S: garantisco la validità dei test, coordino un team di 4 persone
    e seguo gli audit dei clienti del settore lusso.</p></div>''', unsafe_allow_html=True)
with b2:
    st.markdown('''<div class="area"><h4>✅ Qualità & non conformità</h4>
    <p>Gestione di reclami, resi e difetti con quantificazione dei costi di non qualità; tracciabilità dei lotti,
    analisi delle cause e azioni correttive.</p></div>''', unsafe_allow_html=True)
with b3:
    st.markdown('''<div class="area"><h4>📚 Ricerca scientifica</h4>
    <p>Test e reportistica per un progetto di ricerca a bando. Coautore di 3 pubblicazioni scientifiche
    peer-reviewed in chimica farmaceutica (2019–2020).</p></div>''', unsafe_allow_html=True)
st.markdown('<p class="small-note">Formazione tecnica: Perito Chimico e Laurea in Scienze Farmaceutiche Applicate '
            '(Controllo Qualità). Prima ancora, conduzione di processi chimici industriali su turni.</p>',
            unsafe_allow_html=True)

# ---------------------------------------------------------------
# Strumenti costruiti
# ---------------------------------------------------------------
st.markdown('<div class="section-h">Strumenti che ho costruito</div>', unsafe_allow_html=True)
st.markdown('<p class="small-note">Nati di mia iniziativa, oggi in uso quotidiano. Tre hanno una demo pubblica '
            'con dati simulati — il codice è su GitHub.</p>', unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown('''<div class="card">
      ''' + preview('dashboard', 'https://dashboard-demo-csozbpyr5u6turrw2n2f6d.streamlit.app/',
                    'Anteprima della dashboard direzionale') + '''
      <h4>Dashboard direzionale <span class="badge">IN USO</span></h4>
      <div class="problema"><b>Problema:</b> oltre 180.000 righe nel gestionale, mai trasformate in una vista
      utile. Il report mensile alla direzione arrivava nella seconda settimana del mese.</div>
      <div class="soluzione"><b>Soluzione:</b> ho esplorato lo schema del database da zero, scritto le query e
      costruito la dashboard: KPI, marginalità per commessa e cliente, andamento a 12 mesi, scostamenti.
      <b>Oggi il report è pronto in due o tre giorni lavorativi dall'inizio del mese</b>, e i numeri si guardano
      quando servono, non quando sono pronti.</div>
      <div class="stack">SQL · Python · Streamlit · Plotly
      &nbsp;→&nbsp; <a href="https://dashboard-demo-csozbpyr5u6turrw2n2f6d.streamlit.app/"><b>prova la demo</b></a>
      &nbsp;·&nbsp; <a href="https://github.com/andrea-milaneschi/Dashboard-demo">codice</a></div>
    </div>''', unsafe_allow_html=True)
with c2:
    st.markdown('''<div class="card">
      ''' + preview('costing', 'https://costing-calculator-demo-6v92mkcpn9sgevzeeagmr4.streamlit.app/',
                    'Anteprima del calcolatore di costi e marginalita') + '''
      <h4>Calcolatore di preventivazione <span class="badge">IN USO</span></h4>
      <div class="problema"><b>Problema:</b> le quotazioni si facevano a intuito. Nessuno sapeva quale margine
      lasciasse davvero un prezzo, né sotto quale soglia si stava lavorando in perdita.</div>
      <div class="soluzione"><b>Soluzione:</b> ho ricostruito la logica di costo, standardizzato i costi e
      definito i target di margine. <b>Il guadagno non è la velocità, è la precisione</b>: ogni preventivo
      parte da un costo ricostruito e da un margine esplicito, non da una stima a occhio.</div>
      <div class="stack">Full costing · costi standard · margine target
      &nbsp;→&nbsp; <a href="https://costing-calculator-demo-6v92mkcpn9sgevzeeagmr4.streamlit.app/"><b>prova la demo</b></a>
      &nbsp;·&nbsp; <a href="https://github.com/andrea-milaneschi/costing-calculator-demo">codice</a></div>
    </div>''', unsafe_allow_html=True)

c3, c4 = st.columns(2)
with c3:
    st.markdown('''<div class="card">
      ''' + preview('qualita', 'https://non-conformit-demo-4uachnft6xqhumpwt4tpx6.streamlit.app/',
                    'Anteprima del registro reclami e controlli dati') + '''
      <h4>Registro reclami e difetti <span class="badge">IN USO</span></h4>
      <div class="problema"><b>Problema:</b> reclami e difetti gestiti a memoria: nessuna statistica, nessun costo.
      Resi e riparazioni gratuite si concedevano senza sapere quanto pesassero.</div>
      <div class="soluzione"><b>Soluzione:</b> registro digitale che traccia causa, azione e costo di ogni caso.
      Non riduce i difetti da solo — <b>ma dice quanto costa ciascun cliente, e quindi con chi ha senso fare
      politiche di reso e riparazione gratuita e con chi no</b>.</div>
      <div class="stack">Node.js · Python · analisi di Pareto
      &nbsp;→&nbsp; <a href="https://non-conformit-demo-4uachnft6xqhumpwt4tpx6.streamlit.app/"><b>prova la demo</b></a>
      &nbsp;·&nbsp; <a href="https://github.com/andrea-milaneschi/Non-conformit-demo">codice</a></div>
    </div>''', unsafe_allow_html=True)
with c4:
    st.markdown('''<div class="card">
      ''' + preview('payroll', 'https://payroll-checks-demo-6fsarjw8uroq4wof87hgwc.streamlit.app/',
                    'Anteprima dei controlli pre-elaborazione paghe') + '''
      <h4>Controlli pre-elaborazione paghe <span class="badge badge-demo">DEMO</span></h4>
      <div class="problema"><b>Problema:</b> un errore che finisce in busta paga non è una riga da
      correggere: è un cedolino da rifare, un conguaglio, una spiegazione da dare.</div>
      <div class="soluzione"><b>Soluzione:</b> sette controlli che girano <b>prima</b> che i cedolini
      escano — anagrafiche duplicate, contratti scaduti, ore fuori scala, quadratura fra presenze e
      cedolino. <b>Ogni controllo è una query SQL</b>, leggibile da chi conosce le paghe ma non Python.</div>
      <div class="stack">SQLite · SQL · Python · Streamlit
      &nbsp;→&nbsp; <a href="https://payroll-checks-demo-6fsarjw8uroq4wof87hgwc.streamlit.app/"><b>prova la demo</b></a>
      &nbsp;·&nbsp; <a href="https://github.com/andrea-milaneschi/payroll-checks-demo">codice</a></div>
    </div>''', unsafe_allow_html=True)

c5, c6 = st.columns(2)
with c5:
    st.markdown('''<div class="card">
      <h4>Trope Filter <span class="badge badge-side">SIDE PROJECT</span></h4>
      <div class="problema"><b>Problema:</b> cercare libri e fumetti per le dinamiche di trama invece che per
      genere, e poter <i>escludere</i> quello che non si vuole leggere.</div>
      <div class="soluzione"><b>Soluzione:</b> prototipo di ricerca a faccette con filtri in AND/NOT, più uno
      studio di fattibilità sulle fonti dati e sui vincoli di licenza. Un esercizio di data design: prima capire
      che dati si possono usare, poi costruirli.</div>
      <div class="stack">Node.js · data design
      &nbsp;→&nbsp; <a href="https://github.com/andrea-milaneschi/Trope-Filter">codice</a></div>
    </div>''', unsafe_allow_html=True)

# ---------------------------------------------------------------
# Roadmap — a cosa sto lavorando
# ---------------------------------------------------------------
st.markdown('''
<style>
.rm-wrap {display:flex; flex-direction:column; gap:14px; margin-top:6px;}
.rm-item {display:flex; gap:16px; align-items:flex-start;}
.rm-rail {display:flex; flex-direction:column; align-items:center; flex:0 0 auto; padding-top:4px;}
.rm-dot {width:13px; height:13px; border-radius:50%; flex:0 0 auto;}
.rm-line {width:2px; flex:1 1 auto; min-height:34px; background:#D7DEE6; margin-top:4px;}
.rm-body {flex:1 1 auto; padding-bottom:2px;}
.rm-title {font-weight:800; color:#102A43; font-size:1.02rem;}
.rm-when {display:inline-block; font-size:11px; font-weight:800; letter-spacing:.06em;
          padding:3px 9px; border-radius:999px; margin-left:8px; vertical-align:2px;}
.rm-desc {color:#42596F; font-size:.94rem; line-height:1.5; margin-top:3px;}
</style>
''', unsafe_allow_html=True)

st.markdown('<div class="section-h">A cosa sto lavorando</div>', unsafe_allow_html=True)
st.markdown('<p class="small-note">Gli strumenti sopra sono in uso. Questi sono i prossimi: dove sto portando '
            'il sistema di controllo nei prossimi mesi.</p>', unsafe_allow_html=True)

ROADMAP = [
    ('#F46036', 'IN CORSO', '#FFF1EC', '#C23B12',
     'Preventivatore 2027',
     'Sto ribaltando tutti i costi aziendali del 2026 per ridistribuire i costi fissi di produzione sulle linee '
     'di prodotto. Obiettivo: prezzi competitivi ma con il break-even di ogni linea sotto controllo. '
     'Lo sto costruendo con il titolare e i commercialisti — prima la strategia di allocazione, poi lo strumento.'),
    ('#345995', 'PROSSIMO', '#EAF0F8', '#1F4278',
     'Dashboard su dati reali, in automatico',
     'Oggi le estrazioni dal gestionale sono ancora un passaggio manuale. Il passo successivo è collegare la '
     'dashboard direttamente alla sorgente, con i controlli di quadratura che girano prima della pubblicazione.'),
    ('#5B7C99', 'ESPLORO', '#EEF2F6', '#3B5266',
     'Forecast e budget per linea',
     'Chiudere il cerchio: dal consuntivo al budget dell\'anno successivo, con scostamenti calcolati in automatico. '
     'È la parte che sto studiando ora nel Master e che voglio portare in azienda.'),
]

html = '<div class="rm-wrap">'
for i, (dot, when, bg, fg, titolo, desc) in enumerate(ROADMAP):
    line = '<div class="rm-line"></div>' if i < len(ROADMAP) - 1 else ''
    html += (f'<div class="rm-item"><div class="rm-rail">'
             f'<div class="rm-dot" style="background:{dot};"></div>{line}</div>'
             f'<div class="rm-body"><span class="rm-title">{titolo}</span>'
             f'<span class="rm-when" style="background:{bg};color:{fg};">{when}</span>'
             f'<div class="rm-desc">{desc}</div></div></div>')
html += '</div>'
st.markdown(html, unsafe_allow_html=True)

# ---------------------------------------------------------------
# Esperienza
# ---------------------------------------------------------------
st.markdown('<div class="section-h">Esperienza</div>', unsafe_allow_html=True)
st.markdown('''
<div class="exp">
  <h4>Responsabile Laboratorio Controllo Qualità e R&S</h4>
  <div class="meta">Tecnomet S.r.l. (Tecknolab) · Civitella in Val di Chiana (AR)</div>
  <div class="range">Giugno 2024 → oggi</div>
  <ul>
    <li>Ho progettato e gestisco il sistema di reporting aziendale: KPI e report periodici per la direzione su estrazioni gestionali (oltre 180.000 righe)</li>
    <li>Analizzo costi, marginalità e redditività per commessa, tipologia di lavorazione e cliente</li>
    <li>Ho ideato un calcolatore di preventivazione che standardizza i costi e definisce i target di margine</li>
    <li>Gestisco il budget di funzione e ne monitoro gli scostamenti rispetto ai valori approvati</li>
    <li>Collaboro con produzione e amministrazione per consuntivazione e quadratura dei dati; individuo anomalie e propongo azioni correttive</li>
    <li>Coordino un team di 4 persone e seguo gli audit dei clienti del settore lusso</li>
  </ul>
</div>
<div class="exp">
  <h4>Ufficio Qualità</h4>
  <div class="meta">Teknomet S.r.l. · Civitella in Val di Chiana (AR)</div>
  <div class="range">Ottobre 2023 → Giugno 2024</div>
  <ul>
    <li>Analisi dei resi clienti con quantificazione dei costi di non qualità; definizione di indicatori di produzione e tracciabilità dei lotti</li>
  </ul>
</div>
<div class="exp">
  <h4>Tecnico di Laboratorio</h4>
  <div class="meta">Tecnomet S.r.l. (Tecknolab) · Civitella in Val di Chiana (AR)</div>
  <div class="range">Settembre 2021 → Settembre 2023</div>
  <ul>
    <li>Rapporti con clienti e fornitori in sostituzione della responsabile; test e reportistica per un progetto di ricerca a bando</li>
  </ul>
</div>
<div class="exp">
  <h4>Operatore di Produzione</h4>
  <div class="meta">Sims S.r.l. · Reggello (FI)</div>
  <div class="range">Settembre 2020 → Luglio 2021</div>
  <ul>
    <li>Conduzione di processi chimici industriali su turni</li>
  </ul>
</div>
''', unsafe_allow_html=True)

# ---------------------------------------------------------------
# Formazione + Competenze
# ---------------------------------------------------------------
col_f, col_s = st.columns([1, 1])
with col_f:
    st.markdown('<div class="section-h">Formazione</div>', unsafe_allow_html=True)
    st.markdown('''
- **Master in Controllo di Gestione** — 24ORE Business School · *in corso, 2026*
- **Mini Master in Controllo di Gestione** — Confindustria Toscana Sud · *2025*
- **Laurea Triennale in Scienze Farmaceutiche Applicate**, Controllo Qualità — Università di Firenze · *2019*
- **Diploma di Perito Chimico** — ITIS G. Ferraris, San Giovanni Valdarno · *2015*
''')
with col_s:
    st.markdown('<div class="section-h">Competenze tecniche</div>', unsafe_allow_html=True)
    pills = ['Excel avanzato', 'Tabelle pivot', 'SQL', 'Python', 'pandas', 'Streamlit', 'Plotly',
             'Gestionali / ERP', 'Contabilità analitica', 'Costi standard', 'Analisi scostamenti',
             'Budget di funzione', 'KPI & reporting', 'OIC · IAS/IFRS', 'AI come strumento']
    st.markdown('<div>' + ''.join(f'<span class="pill">{p}</span>' for p in pills) + '</div>',
                unsafe_allow_html=True)
    st.markdown('<div style="height:14px"></div>', unsafe_allow_html=True)
    st.markdown('**Lingue** · Italiano madrelingua · Inglese tecnico (lettura C1, conversazione B1)')

# ---------------------------------------------------------------
# Pubblicazioni & altro
# ---------------------------------------------------------------
st.markdown('<div class="section-h">Pubblicazioni scientifiche</div>', unsafe_allow_html=True)
st.markdown('<p class="small-note">Coautore di tre articoli peer-reviewed in chimica farmaceutica, '
            'durante il percorso di laboratorio e ricerca.</p>', unsafe_allow_html=True)
st.markdown('''
<style>
.paper {border-left: 3px solid #F46036; padding: 2px 0 2px 14px; margin-bottom: 13px;}
.paper .t {font-weight: 700; color: #102A43; font-size: 0.97rem; line-height: 1.4;}
.paper .a {color: #5A6B7B; font-size: 0.86rem; margin-top: 3px; line-height: 1.45;}
.paper .r {color: #345995; font-size: 0.85rem; font-weight: 600; margin-top: 3px;}
</style>
<div class="paper">
  <div class="t">Azidothymidine "Clicked" into 1,2,3-Triazoles: First Report on Carbonic
  Anhydrase-Telomerase Dual-Hybrid Inhibitors</div>
  <div class="a">Berrino E., Angeli A., Zhdanov D.D., Kiryukhina A.P., <b>Milaneschi A.</b>, De Luca A.,
  Bozdag M., Carradori S., Selleri S., Bartolucci G., Peat T.S., Ferraroni M., Supuran C.T., Carta F.</div>
  <div class="r">Journal of Medicinal Chemistry · 2020 · 63(13):7392–7409 ·
  <a href="https://doi.org/10.1021/acs.jmedchem.0c00636">doi:10.1021/acs.jmedchem.0c00636</a></div>
</div>
<div class="paper">
  <div class="t">Evaluation of Thio- and Seleno-Acetamides Bearing Benzenesulfonamide as Inhibitor of
  Carbonic Anhydrases from Different Pathogenic Bacteria</div>
  <div class="a">Angeli A., Pinteala M., Maier S.S., Simionescu B.C., <b>Milaneschi A.</b>, Abbas G.,
  Del Prete S., Capasso C., Capperucci A., Tanini D., Carta F., Supuran C.T.</div>
  <div class="r">International Journal of Molecular Sciences · 2020 · 21(2):598 ·
  <a href="https://doi.org/10.3390/ijms21020598">doi:10.3390/ijms21020598</a></div>
</div>
<div class="paper">
  <div class="t">Synthesis of thio- and seleno-acetamides bearing benzenesulfonamide as potent
  inhibitors of human carbonic anhydrase II and XII</div>
  <div class="a">Tanini D., Capperucci A., Scopelliti M., <b>Milaneschi A.</b>, Angeli A., Supuran C.T.</div>
  <div class="r">Bioorganic Chemistry · 2019 · 89:102984 ·
  <a href="https://doi.org/10.1016/j.bioorg.2019.102984">doi:10.1016/j.bioorg.2019.102984</a></div>
</div>
''', unsafe_allow_html=True)

st.markdown('<div class="section-h">Altro</div>', unsafe_allow_html=True)
st.markdown('''
<div class="pub"><b>Side project:</b> videogioco tattico originale in sviluppo con Godot Engine — game loop,
bilanciamento e architettura progettati da zero.</div>
<div class="pub">Patente B, automunito. Residente in Valdarno, a circa 40 minuti da Arezzo e collegato a Firenze
da treno diretto.</div>
''', unsafe_allow_html=True)

# ---------------------------------------------------------------
# Contatti
# ---------------------------------------------------------------
st.markdown('<div class="section-h">Contatti</div>', unsafe_allow_html=True)
st.markdown('''
Per proposte di lavoro, discussioni su controllo di gestione, o qualsiasi domanda:

📧 **[andreamilaneschi95@gmail.com](mailto:andreamilaneschi95@gmail.com)**

🔗 **[github.com/andrea-milaneschi](https://github.com/andrea-milaneschi)**
''')

st.divider()
st.markdown('CV interattivo costruito con Streamlit — '
            '[codice](https://github.com/andrea-milaneschi/digital-resume) · '
            'Demo live: [dashboard direzionale](https://dashboard-demo-csozbpyr5u6turrw2n2f6d.streamlit.app/) · '
            '[calcolatore costi](https://costing-calculator-demo-6v92mkcpn9sgevzeeagmr4.streamlit.app/) · '
            '[registro qualità](https://non-conformit-demo-4uachnft6xqhumpwt4tpx6.streamlit.app/)')
