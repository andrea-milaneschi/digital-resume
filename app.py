"""
Digital Resume — Andrea Milaneschi
Analista dati & Controllo di gestione.
Costruito con Streamlit. Dati reali dal CV; grafico "assaggio" con dati illustrativi.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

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
  📱 +39 392 055 6481 &nbsp;·&nbsp;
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
    ('3', 'strumenti di controllo in uso'),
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
guidano quotazioni e decisioni della direzione. Il Master 24ORE mi sta dando la struttura formale — budget,
forecast, principi contabili OIC e IAS/IFRS — a un percorso che avevo già iniziato dai numeri veri.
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
    <p>Guido il laboratorio controllo qualità e R&S: garantisco la validità dei test, coordino un team di 3 persone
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
      <h4>Dashboard direzionale <span class="badge">IN USO</span></h4>
      <div class="problema"><b>Problema:</b> oltre 180.000 righe nel gestionale, mai trasformate in una vista utile.</div>
      <div class="soluzione"><b>Soluzione:</b> ho esplorato lo schema del database da zero, scritto le query e
      costruito la dashboard: KPI, marginalità per commessa e cliente, andamento a 12 mesi, scostamenti.
      Oggi supporta le decisioni della direzione.</div>
      <div class="stack">SQL · Python · Streamlit · Plotly
      &nbsp;→&nbsp; <a href="https://github.com/andrea-milaneschi/Dashboard-demo">demo</a></div>
    </div>''', unsafe_allow_html=True)
with c2:
    st.markdown('''<div class="card">
      <h4>Calcolatore di preventivazione <span class="badge">IN USO</span></h4>
      <div class="problema"><b>Problema:</b> quotazioni fatte a mano, lente e incoerenti tra loro.</div>
      <div class="soluzione"><b>Soluzione:</b> ho ricostruito la logica di costo, standardizzato i costi e
      definito i target di margine a tutela della marginalità. Supporta quotazioni e studi di fattibilità.</div>
      <div class="stack">Full costing · costi standard · margine target
      &nbsp;→&nbsp; <a href="https://github.com/andrea-milaneschi/costing-calculator-demo">demo</a></div>
    </div>''', unsafe_allow_html=True)

c3, c4 = st.columns(2)
with c3:
    st.markdown('''<div class="card">
      <h4>Registro reclami e difetti <span class="badge">IN USO</span></h4>
      <div class="problema"><b>Problema:</b> reclami e difetti gestiti a memoria: nessuna statistica, nessun costo.</div>
      <div class="soluzione"><b>Soluzione:</b> registro digitale che traccia causa, azione e costo di ogni caso,
      quantifica il costo della non qualità e mostra su quali problemi conviene intervenire per primi.</div>
      <div class="stack">Node.js · Python · analisi di Pareto
      &nbsp;→&nbsp; <a href="https://github.com/andrea-milaneschi/Non-conformit-demo">demo</a></div>
    </div>''', unsafe_allow_html=True)
with c4:
    st.markdown('''<div class="card">
      <h4>Trope Filter <span class="badge badge-side">SIDE PROJECT</span></h4>
      <div class="problema"><b>Problema:</b> cercare libri e fumetti per dinamiche di trama, non per genere.</div>
      <div class="soluzione"><b>Soluzione:</b> motore di ricerca a faccette con filtri in AND/NOT, database SQLite
      progettato da zero e pipeline dati con vincoli di licenza scritti nello schema. Un progetto di data design.</div>
      <div class="stack">SQLite · Node.js · schema & query design
      &nbsp;→&nbsp; <a href="https://github.com/andrea-milaneschi/Trope-Filter">codice</a></div>
    </div>''', unsafe_allow_html=True)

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
    <li>Coordino un team di 3 persone e seguo gli audit dei clienti del settore lusso</li>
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
st.markdown('<div class="section-h">Ricerca & altro</div>', unsafe_allow_html=True)
st.markdown('''
<div class="pub">Coautore di <b>tre pubblicazioni scientifiche peer-reviewed</b> in chimica farmaceutica (2019–2020).</div>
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
            'Demo: [dashboard direzionale](https://github.com/andrea-milaneschi/Dashboard-demo) · '
            '[calcolatore costi](https://github.com/andrea-milaneschi/costing-calculator-demo) · '
            '[registro qualità](https://github.com/andrea-milaneschi/Non-conformit-demo)')
