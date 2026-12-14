import re
from urllib.parse import urlparse
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Small, transparent synthetic teaching set. Not a production threat feed.
SAFE_EXAMPLES = [
    "https://www.wikipedia.org", "https://www.python.org", "https://www.microsoft.com",
    "https://www.nationalcybercrime.gov.in", "https://www.rbi.org.in",
    "https://www.example.com/about", "https://www.openai.com/research",
    "https://docs.python.org/3/library", "https://www.google.com/search?q=security",
    "https://www.university.example.edu/student-portal"
]
SUSPICIOUS_EXAMPLES = [
    "http://account-verify.example.test/login", "http://secure-update.example.test/urgent",
    "http://bank-alert.example.test/confirm-identity", "http://free-prize.example.test/claim-now",
    "http://payment-refund.example.test/upi-pin", "http://password-reset-now.example.test",
    "http://verify-wallet.example.test/connect", "http://delivery-fee.example.test/pay",
    "http://support-team.example.test/otp-confirm", "http://signin-warning.example.test/restore"
]

def _model():
    texts = SAFE_EXAMPLES + SUSPICIOUS_EXAMPLES
    labels = [0] * len(SAFE_EXAMPLES) + [1] * len(SUSPICIOUS_EXAMPLES)
    model = Pipeline([
        ("tfidf", TfidfVectorizer(analyzer="char", ngram_range=(2, 5), min_df=1)),
        ("clf", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=7))
    ])
    model.fit(texts, labels)
    return model

_MODEL = _model()

def analyze_url(url):
    raw = (url or "").strip()
    if not raw:
        return {"error": "Please enter a URL."}
    candidate = raw if "://" in raw else "https://" + raw
    parsed = urlparse(candidate)
    host = parsed.hostname or ""
    reasons = []
    if parsed.scheme != "https":
        reasons.append("URL does not use HTTPS")
    if "@" in parsed.netloc:
        reasons.append("Contains an @ symbol in the network location")
    if len(host) > 45:
        reasons.append("Unusually long hostname")
    if host.count("-") >= 2:
        reasons.append("Hostname contains multiple hyphens")
    if re.search(r"\d{5,}", host):
        reasons.append("Hostname contains a long digit sequence")
    if len(parsed.path) > 65:
        reasons.append("Unusually long URL path")
    probability = float(_MODEL.predict_proba([candidate])[0][1])
    # Heuristic indicators are deliberately shown separately from model score.
    return {
        "input": raw,
        "normalized_url": candidate,
        "hostname": host or "Could not parse hostname",
        "synthetic_model_suspicion_score_percent": round(probability * 100, 1),
        "heuristic_indicators": reasons,
        "teaching_label": "Review carefully" if probability >= 0.5 or reasons else "No obvious indicator found",
        "limitations": [
            "Trained on a tiny synthetic teaching dataset, not real threat intelligence.",
            "A low score does not mean a URL is safe; a high score does not prove maliciousness.",
            "The app does not open, visit, crawl, or submit the URL anywhere."
        ]
    }
