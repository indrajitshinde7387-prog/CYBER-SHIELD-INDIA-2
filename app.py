import streamlit as st
import pandas as pd
import plotly.express as px
from modules.intelligence import load_dataset, build_kpis
from modules.evidence import analyze_file, analyze_email_header, analyze_logs, make_report
from modules.awareness import CONTENT
from modules.phishing import analyze_url

st.set_page_config(page_title="CYBER-SHIELD INDIA", page_icon="🛡️", layout="wide")
st.markdown("""
<style>
.main {background:#0b1220;}
[data-testid="stSidebar"] {background:#111c2e;}
h1,h2,h3 {color:#e8f1ff;}
div[data-testid="stMetric"] {background:#14243a;padding:14px;border-radius:12px;border:1px solid #29415f;}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ CYBER-SHIELD INDIA")
st.caption("National Cybercrime Intelligence & Prevention Platform • Educational / Demonstration Build")
st.warning("DEMO ONLY: This platform uses synthetic data. Do not upload real victim data, passwords, private documents, or confidential evidence.")

page = st.sidebar.radio("Platform Modules", [
    "Overview", "A. Cybercrime Intelligence", "B. Digital Evidence Lab",
    "C. Cyber Awareness", "D. AI Phishing Checker", "E. India Interactive Map", "About & Responsible Use"
])

if page == "Overview":
    st.subheader("One platform. Three defensive capabilities.")
    a,b,c = st.columns(3)
    a.metric("Core modules", "03")
    b.metric("Dataset", "Synthetic")
    c.metric("Languages", "3")
    st.markdown("""
    - **Intelligence:** explore simulated cybercrime patterns by state, month and category.
    - **Evidence Lab:** inspect a file's basic metadata and SHA-256 hash, parse pasted email headers, and summarize sample logs.
    - **Awareness:** learn practical prevention steps in Marathi, Hindi and English.
    """)
    st.info("This is a portfolio prototype, not an official government system, live threat-intelligence feed, or forensic certification tool.")

elif page == "A. Cybercrime Intelligence":
    st.subheader("Cybercrime Intelligence Dashboard")
    df = load_dataset()
    k = build_kpis(df)
    x1,x2,x3,x4 = st.columns(4)
    x1.metric("Simulated incidents", f"{k['incidents']:,}")
    x2.metric("States / UTs", k["states"])
    x3.metric("Fraud category", k["top_category"])
    x4.metric("Latest month", k["latest_month"])
    left,right = st.columns(2)
    with left:
        st.plotly_chart(px.line(df.groupby("month",as_index=False)["incidents"].sum(),
            x="month",y="incidents",markers=True,title="Monthly simulated incident trend"), use_container_width=True)
    with right:
        st.plotly_chart(px.bar(df.groupby("category",as_index=False)["incidents"].sum().sort_values("incidents",ascending=False),
            x="category",y="incidents",title="Category distribution"), use_container_width=True)
    st.plotly_chart(px.bar(df.groupby("state",as_index=False)["incidents"].sum().sort_values("incidents",ascending=False).head(12),
        x="state",y="incidents",title="Top 12 states in synthetic dataset"), use_container_width=True)
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.download_button("Download synthetic dataset (CSV)", df.to_csv(index=False).encode(), "synthetic_cybercrime_data.csv", "text/csv")

elif page == "B. Digital Evidence Lab":
    st.subheader("Digital Evidence Analysis Lab")
    st.caption("Local, basic inspection only. Analysis runs within this app session; files are not sent to a server by this code.")
    tab1,tab2,tab3 = st.tabs(["File metadata & hash", "Email header", "Log summary"])
    with tab1:
        uploaded = st.file_uploader("Choose a demo file", type=None, key="evidence_file")
        if uploaded:
            result = analyze_file(uploaded)
            st.json(result)
            st.success("SHA-256 calculated. Preserve the original file and record who handled it and when.")
            st.download_button("Download evidence note", make_report("File Analysis", result), "evidence_note.txt")
    with tab2:
        raw = st.text_area("Paste a SAMPLE email header (remove personal information)", height=200,
            placeholder="From: alerts@example.test\\nTo: demo@example.test\\nSubject: Sample notice\\nReceived: ...")
        if st.button("Analyze sample header"):
            result = analyze_email_header(raw)
            st.json(result)
            st.download_button("Download header note", make_report("Email Header Analysis", result), "email_header_note.txt")
    with tab3:
        logtext = st.text_area("Paste SAMPLE application/security logs", height=200,
            placeholder="2026-01-01 10:00:00 INFO demo login successful\\n2026-01-01 10:01:00 WARN demo failed login")
        if st.button("Summarize sample logs"):
            result = analyze_logs(logtext)
            st.json(result)
            st.download_button("Download log note", make_report("Log Summary", result), "log_summary.txt")

elif page == "C. Cyber Awareness":
    st.subheader("Cyber Awareness & Prevention Portal")
    lang = st.selectbox("Language / भाषा", ["मराठी", "हिन्दी", "English"])
    for item in CONTENT[lang]:
        with st.expander(item["title"]):
            st.write(item["body"])
    st.info("If you are in India and need to report a cyber financial fraud, use the official National Cyber Crime Reporting Portal or call 1930. Verify current official instructions before submitting.")

else:
    st.subheader("About this project")
    st.write("CYBER-SHIELD INDIA is an independent educational portfolio prototype.")
    st.markdown("""
    **Responsible-use boundaries**
    - All bundled incident records are fictional and generated for demonstration.
    - Never upload real victim records, credentials, private keys, or confidential case files.
    - Hash values help check file integrity; they do not prove authenticity or guilt.
    - Email-header and log summaries are indicators for human review, not attribution.
    - Do not use this prototype to accuse, track, or identify individuals.
    """)
    st.write("Suggested next steps: add tests, document data provenance, validate accessibility, and deploy only after a privacy/security review.")
