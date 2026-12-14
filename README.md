# 🛡️ CYBER-SHIELD INDIA
### National Cybercrime Intelligence & Prevention Platform — Educational Prototype

A GitHub-ready defensive cybersecurity portfolio project combining:
1. **Cybercrime Intelligence Dashboard** — synthetic trend analysis, category distribution, state-wise and monthly charts.
2. **Digital Evidence Lab** — basic file metadata + SHA-256, email-header parsing, sample log summaries, downloadable notes.
3. **Cyber Awareness Portal** — prevention guidance in Marathi, Hindi and English.
4. **AI-Assisted Phishing Checker** — a small scikit-learn classifier trained only on synthetic examples, plus transparent URL heuristics. It never visits submitted URLs.
5. **Interactive India Map** — interactive state-level bubble visualization using fictional demonstration counts.

> **Important:** This is an independent educational demonstration, not an official government platform, live cybercrime database, forensic suite, or source of legal advice. Bundled records are synthetic. Do not upload real victim data or confidential evidence.

## Features
- Interactive Streamlit dashboard with Plotly charts
- Filterable / downloadable synthetic CSV data
- File size, extension and SHA-256 calculation
- Basic email header field extraction
- Simple log-level counts
- Downloadable evidence notes
- Three-language awareness content
- Privacy-first demo design and responsible-use notices

## Tech stack
Python 3.10+, Streamlit, Pandas, Plotly, scikit-learn, Python standard library.

## Run locally
```bash
git clone https://github.com/YOUR-USERNAME/CYBER-SHIELD-INDIA.git
cd CYBER-SHIELD-INDIA
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL shown in your terminal (usually `http://localhost:8501`).

## Repository structure
```text
CYBER-SHIELD-INDIA/
├── app.py
├── data/
│   └── synthetic_cybercrime.csv
├── modules/
│   ├── __init__.py
│   ├── awareness.py
│   ├── evidence.py
│   └── intelligence.py
├── reports/
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

## Dataset statement
`data/synthetic_cybercrime.csv` contains fictional aggregate counts created for visualization and testing. It does not represent actual police records, official statistics, named victims, or real incidents. Do not cite it as a factual national cybercrime report.

## Evidence Lab limitations
- SHA-256 supports integrity comparison; it does not establish authenticity, ownership, origin, or guilt.
- Email headers can be forged, altered, or incomplete. A parsed field is not proof of sender identity.
- Log summaries use basic keyword counting and are not an incident verdict.
- The prototype does not claim forensic soundness or chain-of-custody compliance.
- Use only files and data you are authorized to examine.

## Suggested roadmap
- [ ] Add unit tests for parsing, hashing, phishing classifier and dataset validation
- [ ] Add dataset schema documentation and a synthetic-data generator
- [ ] Add date/category/state filters and exportable monthly PDF reports
- [ ] Add role-based access only if a secure backend is introduced
- [ ] Add accessibility checks and responsive UI tests
- [ ] Conduct privacy and security review before any public deployment

## Screenshots
Add genuine screenshots of your running application to `docs/screenshots/` and embed them here. Do not use fabricated dashboard screenshots.

## Contributing
Issues and pull requests are welcome. Keep contributions defensive, privacy-preserving and based on synthetic or properly authorized data.

## License
MIT — see [LICENSE](LICENSE).

## New modules in this version

### AI-assisted phishing checker
Uses a small character n-gram TF-IDF + Logistic Regression model trained on hand-written synthetic URL examples. It also displays simple heuristic indicators. This is a learning demo, not a reliable detector: do not use its score to make security decisions.

### Interactive India map
Uses approximate state/UT centroid coordinates and fictional counts to show an interactive bubble map. The counts are not government statistics and must not be presented as real-world trends.
