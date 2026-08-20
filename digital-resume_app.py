import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(
    page_title="Andrea Milaneschi",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .header-block {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 40px 30px;
        border-radius: 10px;
        color: white;
        margin-bottom: 30px;
    }
    .header-block h1 {
        margin: 0;
        font-size: 2.5em;
        font-weight: 800;
    }
    .header-block p {
        margin: 10px 0 0 0;
        font-size: 1.2em;
        opacity: 0.95;
    }
    .tagline {
        font-size: 1.1em;
        font-weight: 600;
        color: #667eea;
        margin: 20px 0;
    }
    .section-title {
        font-size: 1.4em;
        font-weight: 700;
        margin-top: 30px;
        margin-bottom: 15px;
        color: #333;
        border-bottom: 3px solid #667eea;
        padding-bottom: 10px;
    }
    .build-item {
        background: #f8f9ff;
        padding: 15px;
        margin-bottom: 15px;
        border-left: 4px solid #667eea;
        border-radius: 5px;
    }
    .build-item h4 {
        margin: 0 0 8px 0;
        color: #667eea;
    }
    .build-item p {
        margin: 5px 0;
        font-size: 0.95em;
        color: #555;
    }
    .metric-box {
        background: white;
        padding: 20px;
        border-radius: 8px;
        border: 1px solid #e0e0e0;
        text-align: center;
    }
    .metric-box h3 {
        margin: 0 0 10px 0;
        font-size: 0.9em;
        color: #999;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .metric-box .value {
        font-size: 2em;
        font-weight: 800;
        color: #667eea;
    }
    .exp-item {
        background: white;
        padding: 20px;
        margin-bottom: 15px;
        border-radius: 8px;
        border-left: 4px solid #764ba2;
    }
    .exp-item h4 {
        margin: 0 0 5px 0;
        color: #333;
    }
    .exp-item .company {
        color: #764ba2;
        font-weight: 600;
        font-size: 0.95em;
    }
    .exp-item .range {
        color: #999;
        font-size: 0.9em;
        margin-bottom: 10px;
    }
    .exp-item ul {
        margin: 10px 0 0 0;
        padding-left: 20px;
    }
    .exp-item li {
        margin-bottom: 6px;
        font-size: 0.95em;
        color: #555;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="header-block">
    <h1>Andrea Milaneschi</h1>
    <p>Costruisco strumenti interni che tolgono lavoro ripetitivo alle persone</p>
</div>
""", unsafe_allow_html=True)

# Contact info
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("📧 **Email**  \nandreamilaneschi95@gmail.com")
with col2:
    st.markdown("📱 **Telefono**  \n+39 392 055 6481")
with col3:
    st.markdown("📍 **Ubicazione**  \nTerranuova Bracciolini (AR)")
with col4:
    st.markdown("🌐 **GitHub**  \ngithub.com/andrea-milaneschi")

st.divider()

# Tagline
st.markdown("""
<p class="tagline">
Da tre anni costruisco strumenti che nessuno mi ha chiesto: calcolatori, dashboard, automazioni.
Python, SQL e Streamlit imparati da autodidatta con l'AI. Tutto in uso quotidiano.
Cerco un ruolo dove questo sia il lavoro, non il ritaglio.
</p>
""", unsafe_allow_html=True)

st.divider()

# Cosa ho costruito
st.markdown('<h2 class="section-title">Cosa ho costruito</h2>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="build-item">
        <h4>Calcolatore preventivazione</h4>
        <p><strong>Il problema:</strong> Quotazioni che richiedevano ore e davano risultati incoerenti.</p>
        <p><strong>La soluzione:</strong> Ho ricostruito la logica di costo, standardizzato i target, trasformato in strumento. In uso quotidiano.</p>
        <p><em>Stack: Python + Excel avanzato, target costing</em></p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="build-item">
        <h4>Dashboard direzionale</h4>
        <p><strong>Il problema:</strong> 180.000+ righe dal gestionale che nessuno guardava.</p>
        <p><strong>La soluzione:</strong> Query SQL esplorando lo schema da zero, KPI rolling 12 mesi, scostamenti, marginalità. Supporta le decisioni della direzione.</p>
        <p><em>Stack: Python + SQL + Streamlit + Plotly</em></p>
    </div>
    """, unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="build-item">
        <h4>Automazione raccolta dati</h4>
        <p><strong>Il problema:</strong> Decine di minuti/settimana di copia-incolla manuali.</p>
        <p><strong>La soluzione:</strong> Python + VBA che automatizza il flusso. Il team ha recuperato tempo per fare cose che contano.</p>
        <p><em>Stack: Python + VBA + Google Sheets API</em></p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="build-item">
        <h4>Portale clienti + assistente</h4>
        <p><strong>Il problema:</strong> Le stesse domande ricorrenti arrivavano ogni giorno dal customer service.</p>
        <p><strong>La soluzione:</strong> Prototipo di portale dove i clienti consultano lo stato commesse e ricevono risposte attingendo ai dati reali.</p>
        <p><em>Stack: Node.js + no-code + AI</em></p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# Demo widget
st.markdown('<h2 class="section-title">Demo: Calcolatore preventivazione</h2>', unsafe_allow_html=True)
st.markdown("Questo è il tipo di strumento che costruisco. Prova i parametri e vedi come cambiano costi e margini.")

col1, col2, col3 = st.columns(3)

with col1:
    worktype = st.selectbox("Tipo di lavorazione", ["Verniciatura", "Galvanica", "PVD", "Assemblaggio"])
with col2:
    quantity = st.slider("Quantità pezzi", 10, 10000, 500, step=50)
with col3:
    urgency = st.checkbox("Lavorazione urgente (+15%)")

# Logica demo
cost_base = {"Verniciatura": 2.50, "Galvanica": 3.20, "PVD": 5.80, "Assemblaggio": 1.80}[worktype]

# Economia di scala
scale_factor = 1.0 if quantity < 100 else (0.95 if quantity < 500 else (0.90 if quantity < 2000 else 0.85))
cost_scaled = cost_base * scale_factor

# Urgency
if urgency:
    cost_final = cost_scaled * 1.15
else:
    cost_final = cost_scaled

# Margine target
target_margin_pct = 0.40
price_suggested = cost_final * (1 + target_margin_pct)

total_cost = cost_final * quantity
total_price = price_suggested * quantity
total_margin = total_price - total_cost

st.markdown("---")

m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown(f"""
    <div class="metric-box">
        <h3>Costo unitario</h3>
        <div class="value">€ {cost_final:.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown(f"""
    <div class="metric-box">
        <h3>Prezzo suggerito</h3>
        <div class="value">€ {price_suggested:.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class="metric-box">
        <h3>Margine %</h3>
        <div class="value">{target_margin_pct*100:.0f}%</div>
    </div>
    """, unsafe_allow_html=True)

with m4:
    st.markdown(f"""
    <div class="metric-box">
        <h3>Margine totale</h3>
        <div class="value">€ {total_margin:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

col_left, col_right = st.columns(2)
with col_left:
    st.metric("Costo totale", f"€ {total_cost:,.2f}")
with col_right:
    st.metric("Ricavo totale", f"€ {total_price:,.2f}")

st.divider()

# Esperienza
st.markdown('<h2 class="section-title">Esperienza</h2>', unsafe_allow_html=True)

st.markdown("""
<div class="exp-item">
    <h4>Responsabile Laboratorio CQ e R&S</h4>
    <div class="company">Tecnomet S.r.l. · Civitella in Val di Chiana (AR)</div>
    <div class="range">Giugno 2024 → Oggi</div>
    <ul>
        <li>Guido il laboratorio controllo qualità e R&S di un'azienda della filiera del lusso (trattamenti superficiali)</li>
        <li>Ho costruito da solo: calcolatore preventivazione lavorazioni, dashboard direzionale su 180k+ righe, reporting KPI</li>
        <li>Analizzo fornitori e materiali alternativi; coordino team di 3 persone; seguo audit e compliance REACH/PFAS</li>
        <li>Stack: Python, SQL, Streamlit, Excel avanzato, AI quotidiano</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="exp-item">
    <h4>Addetto Ufficio Qualità</h4>
    <div class="company">Teknomet S.r.l. · Civitella in Val di Chiana (AR)</div>
    <div class="range">Ottobre 2023 → Giugno 2024</div>
    <ul>
        <li>KPI di produzione e analisi costi di non qualità</li>
        <li>Tracciabilità lotti e miglioramento continuo</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="exp-item">
    <h4>Tecnico di Laboratorio</h4>
    <div class="company">Tecnomet S.r.l. · Civitella in Val di Chiana (AR)</div>
    <div class="range">Settembre 2021 → Settembre 2023</div>
    <ul>
        <li>Test e reportistica per progetto R&S a bando</li>
        <li>Rapporti con clienti e fornitori (in sostituzione della responsabile)</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="exp-item">
    <h4>Operatore di Produzione</h4>
    <div class="company">Sims S.r.l. · Reggello (FI)</div>
    <div class="range">Settembre 2020 → Luglio 2021</div>
    <ul>
        <li>Conduzione di processi chimici industriali (reazioni, distillazioni, purificazioni) su turni</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.divider()

# Formazione
st.markdown('<h2 class="section-title">Formazione</h2>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    **Master in Controllo di Gestione** (in corso, 2026)
    24ORE Business School

    **Mini Master Controllo di Gestione** (2025)
    Confindustria Toscana Sud
    """)

with col2:
    st.markdown("""
    **Laurea Triennale, Scienze Farmaceutiche Applicate** (2015–2019)
    Università di Firenze
    Specializzazione: Controllo Qualità
    """)

st.divider()

# Skills & Tools
st.markdown('<h2 class="section-title">Strumenti & Skills</h2>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    **Linguaggi & Framework**
    - Python (pandas, numpy)
    - SQL
    - Streamlit
    - Node.js
    - VBA
    """)

with col2:
    st.markdown("""
    **Data & Analytics**
    - Plotly
    - Excel avanzato
    - Google Sheets API
    - Database query
    - KPI & Reporting
    """)

with col3:
    st.markdown("""
    **Dominio**
    - Controllo qualità
    - Target costing
    - Preventivazione
    - Marginalità
    - Compliance
    """)

with col4:
    st.markdown("""
    **Metodo**
    - AI come strumento quotidiano
    - Autodidatta
    - Problem-solving iterativo
    - Prototipazione rapida
    - Delivery senza attesa di "perfetto"
    """)

st.divider()

# Footer
st.markdown("""
---
**Contatti:** andreamilaneschi95@gmail.com | +39 392 055 6481 | [GitHub](https://github.com/andrea-milaneschi)

Cerco un ruolo dove le competenze di **builder, automatore e problem-solver** siano il lavoro principale.
Sono disponibile per conversazioni su ruoli in **operations, data analytics, controllo di gestione, o qualsiasi area dove il pensiero sistemico e la capacità di costruire strumenti sia il core**.

*CV interattivo costruito con Streamlit. Code [su GitHub](https://github.com/andrea-milaneschi/digital-resume).*
""")
