# Digital Resume — Andrea Milaneschi

Un CV interattivo costruito con **Streamlit** per mostrare direttamente come lavoro: come costruisco strumenti, che competenze ho, come penso.

## 🚀 Features

- **CV interattivo**: navigazione fluida, design pulito
- **Live demo**: calcolatore di preventivazione (input reali → output costi e margini)
- **Responsive**: mobile e desktop
- **Deploy gratuito** su Streamlit Cloud

## 🛠 Stack

- **Streamlit** — framework (app web in Python, zero JavaScript)
- **Pandas + NumPy** — data manipulation
- **Plotly** — visualizzazioni (se aggiunte dopo)
- **Python 3.8+**

## 📦 Installazione locale

```bash
git clone https://github.com/andrea-milaneschi/digital-resume.git
cd digital-resume
pip install -r requirements.txt
streamlit run app.py
```

L'app gira su `http://localhost:8501`

## 🌐 Deploy su Streamlit Cloud

1. Fai fork del repo su GitHub
2. Vai su [streamlit.io/cloud](https://streamlit.io/cloud)
3. Connetti il repo GitHub
4. Seleziona il branch `main` e lo script `app.py`
5. Deploy automatico — l'app è live in ~1 minuto

Live su: **https://andreamilaneschi.streamlit.app**

## 📝 Contenuti

### Sezioni
- **Header + contatti** — Chi sono, dove trovarmi
- **Cos'ho costruito** — 4 strumenti principali (calcolatore, dashboard, automazioni, portale)
- **Live demo** — Simulazione interattiva del calcolatore preventivazione
- **Esperienza** — Timeline da Operatore a Responsabile Lab
- **Formazione** — Laurea + Master in corso
- **Skills** — Linguaggi, tools, dominio, metodo

### Demo widget

Il **calcolatore di preventivazione** è una versione semplificata del vero strumento che usi:
- Input: tipo lavorazione, quantità, urgenza
- Logica: costo base → economia di scala → urgency markup → target margin
- Output: costo unitario, prezzo suggerito, margine totale

I dati sono **finti** (non aziendali).

## 🎯 Perché questo CV?

La maggior parte dei CV è PDF statico. Questo mostra:
1. **Che sai fare**: una web app interattiva in Python (non una feature, è il prodotto stesso)
2. **Come pensi**: user-centric, responsive, progressivo (parti bene, dopo aggiungo)
3. **Che usi l'AI**: confessato nelle skill ("AI come strumento quotidiano") e evidente nel codice

## 🔧 Personalizzazione

Tutti i dati sono nel file `app.py`. Per modificare:

- **Testo/esperienza**: cerca le sezioni `st.markdown()` e modifica
- **Colori**: le sfumature (`#667eea` → `#764ba2`) sono nel `<style>`
- **Demo logic**: la funzione del calcolatore è in fondo (sezione "Demo widget")
- **Foto**: aggiungi `st.image("path/to/photo.jpg", width=200)` nel header

## 📊 Analytics

Streamlit Cloud fornisce dashboard con visite, sessioni, performance dell'app.

## 📄 CV classico

Se vuoi un CV tradizionale .pdf, controlla la [lettera di presentazione](./LETTERA.md) e il [CV PDF](./CV_Milaneschi_Andrea.pdf) nel repo.

## 🤝 Contatti

- 📧 andreamilaneschi95@gmail.com
- 📱 +39 392 055 6481
- 🔗 [GitHub](https://github.com/andrea-milaneschi)
- 💼 [LinkedIn](https://www.linkedin.com/in/andrea-milaneschi)

---

*Costruito con Streamlit. Source: [GitHub](https://github.com/andrea-milaneschi/digital-resume)*
