import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

BASE = Path(__file__).parent

st.set_page_config(page_title="Netflix Churn Risk", page_icon="🎬", layout="centered")

# ------------------------------------------------------------------ styling
NETFLIX_CSS = """
<style>
#MainMenu, footer {visibility: hidden;}
.block-container {padding-top: 1.5rem; padding-bottom: 3rem; max-width: 820px;}

/* hero */
.hero {background: radial-gradient(circle at 85% 0%, rgba(229,9,20,0.35) 0%, rgba(229,9,20,0) 55%),
       linear-gradient(135deg, #1f0306 0%, #141414 60%);
       border: 1px solid #2a2a2a; border-radius: 12px; padding: 1.8rem 1.8rem 1.5rem 1.8rem; margin-bottom: 1.2rem;}
.brand {color: #E50914; font-weight: 800; letter-spacing: 7px; font-size: 0.8rem; margin: 0;}
.title {font-size: 2.5rem; font-weight: 800; line-height: 1.1; margin: 0.35rem 0 0.4rem 0; color: #fff;}
.title span {color: #E50914;}
.subtitle {color: #B3B3B3; margin: 0; font-size: 1rem;}

/* section labels */
.label {color: #8C8C8C; font-size: 0.75rem; letter-spacing: 2px; font-weight: 700; margin: 0.4rem 0 0.4rem 0;}

/* buttons */
.stButton > button {border-radius: 6px; font-weight: 700; padding: 0.55rem 1rem; border: 1px solid #333; background-color: #1F1F1F; color: #fff;}
.stButton > button:hover {border-color: #E50914; color: #fff;}
.stButton > button[kind="primary"] {background-color: #E50914; border: none;}
.stButton > button[kind="primary"]:hover {background-color: #B20710; color: #fff;}

/* tabs */
.stTabs [data-baseweb="tab-list"] {gap: 1.6rem;}
.stTabs [data-baseweb="tab"] {font-weight: 600;}
.stTabs [aria-selected="true"] {color: #fff;}

/* metric cards */
[data-testid="stMetric"] {background-color: #1F1F1F; padding: 0.9rem 1rem; border-radius: 8px; border: 1px solid #2a2a2a;}
[data-testid="stMetricLabel"] {color: #B3B3B3;}

/* result card */
.result {display: flex; flex-wrap: wrap; align-items: center; gap: 1.5rem; background: #1a1a1a;
         border: 1px solid #2f2f2f; border-radius: 12px; padding: 1.2rem 1.5rem; margin: 1.1rem 0 0.8rem 0;}
.gauge {flex: 0 0 auto;}
.rtext {flex: 1 1 220px;}
.pill {display: inline-block; font-weight: 800; font-size: 0.75rem; letter-spacing: 2px; padding: 0.25rem 0.7rem; border-radius: 999px; margin-bottom: 0.5rem;}
.pill.high {background: rgba(229,9,20,0.18); color: #ff4d55; border: 1px solid #E50914;}
.pill.medium {background: rgba(245,166,35,0.15); color: #F5A623; border: 1px solid #F5A623;}
.pill.low {background: rgba(70,211,105,0.15); color: #46D369; border: 1px solid #46D369;}
.rtitle {font-size: 1.5rem; font-weight: 800; margin: 0 0 0.25rem 0; color: #fff;}
.rmsg {color: #C8C8C8; margin: 0; }

/* key factors */
.factors {background: #1a1a1a; border: 1px solid #2f2f2f; border-radius: 12px; padding: 1rem 1.5rem 0.6rem 1.5rem; margin-bottom: 0.6rem;}
.factor {display: flex; align-items: center; gap: 0.9rem; margin-bottom: 0.7rem;}
.fname {flex: 0 0 130px; color: #E5E5E5; font-weight: 600; font-size: 0.92rem;}
.bar {flex: 1 1 auto; height: 8px; background: #2b2b2b; border-radius: 6px; overflow: hidden;}
.fill {height: 100%; border-radius: 6px;}
.fill.up {background: #E50914;}
.fill.down {background: #46D369;}
.fdir {flex: 0 0 120px; font-size: 0.8rem; color: #9a9a9a; text-align: right;}
.note {color: #8C8C8C; font-size: 0.82rem; margin-top: 0.3rem;}

/* model comparison */
.crow {display: flex; align-items: center; gap: 0.9rem; margin-bottom: 0.55rem;}
.cname {flex: 0 0 150px; color: #E5E5E5; font-weight: 600; font-size: 0.9rem;}
.cbar {flex: 1 1 auto; height: 14px; background: #2b2b2b; border-radius: 4px; overflow: hidden;}
.cfill {height: 100%; border-radius: 4px; background: #5a5a5a;}
.cfill.dep {background: #E50914;}
.cval {flex: 0 0 120px; text-align: right; font-size: 0.85rem; color: #D0D0D0;}
.legend {color: #9a9a9a; font-size: 0.82rem; margin-bottom: 0.7rem;}
.dot {display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin: 0 4px 0 12px;}
.prow {display: flex; align-items: center; gap: 0.9rem; margin-bottom: 0.7rem;}
.pbars {flex: 1 1 auto;}
.pbar {height: 8px; background: #2b2b2b; border-radius: 4px; overflow: hidden; margin: 3px 0;}
.pfill {height: 100%; border-radius: 4px;}
.pfill.rec {background: #E50914;}
.pfill.pre {background: #B3B3B3;}
.pval {flex: 0 0 90px; font-size: 0.8rem; color: #D0D0D0; text-align: right; line-height: 1.25rem;}
.cmp {width: 100%; border-collapse: collapse; font-size: 0.88rem;}
.cmp th {color: #8C8C8C; font-size: 0.72rem; letter-spacing: 1.5px; text-align: right; padding: 0.5rem 0.6rem; border-bottom: 1px solid #333;}
.cmp td {text-align: right; padding: 0.55rem 0.6rem; border-bottom: 1px solid #262626; color: #D0D0D0;}
.cmp th:first-child, .cmp td:first-child {text-align: left;}
.cmp td.best {color: #46D369; font-weight: 800;}
.cmp tr.deployed td {background: rgba(229,9,20,0.12);}
.tag {display: inline-block; font-size: 0.62rem; font-weight: 800; letter-spacing: 1px; color: #fff; background: #E50914; border-radius: 3px; padding: 1px 6px; margin-left: 6px;}
.take {background: #1a1a1a; border: 1px solid #2f2f2f; border-radius: 12px; padding: 1rem 1.3rem; margin: 1rem 0 0.4rem 0; color: #D0D0D0; font-size: 0.92rem;}
</style>
"""
st.markdown(NETFLIX_CSS, unsafe_allow_html=True)


# ------------------------------------------------------------------ load model
@st.cache_resource
def load_files():
    saved = joblib.load(BASE / "churn_model.joblib")
    with open(BASE / "model_info.json") as f:
        info = json.load(f)
    return saved, info


saved, info = load_files()
pipeline = saved["pipeline"]
threshold = saved["threshold"]
ranges = info["ranges"]

NUM_LABELS = {
    "Age": "Age",
    "Tenure_Months": "Tenure",
    "Watch_Hours": "Watch hours",
    "Login_Frequency": "Login frequency",
    "Satisfaction_Score": "Satisfaction",
}

# ------------------------------------------------------------------ helpers
def level_for(score):
    if score >= threshold:
        return "high", "High risk", "Likely to cancel. Consider a retention offer."
    if score >= threshold - 0.10:
        return "medium", "Medium risk", "Showing warning signs. Worth keeping an eye on."
    return "low", "Low risk", "Looks like a stable subscriber."


def gauge_svg(score, css_class):
    colors = {"high": "#E50914", "medium": "#F5A623", "low": "#46D369"}
    arc_len = 3.14159 * 100
    filled = max(0.0, min(score, 1.0)) * arc_len
    return (
        '<svg width="260" height="160" viewBox="0 0 260 160">'
        '<path d="M 30 130 A 100 100 0 0 1 230 130" fill="none" stroke="#2b2b2b" stroke-width="18" stroke-linecap="round"/>'
        f'<path d="M 30 130 A 100 100 0 0 1 230 130" fill="none" stroke="{colors[css_class]}" stroke-width="18" '
        f'stroke-linecap="round" stroke-dasharray="{filled:.1f} {arc_len:.1f}"/>'
        f'<text x="130" y="112" text-anchor="middle" font-size="42" font-weight="800" fill="#ffffff" font-family="sans-serif">{score:.2f}</text>'
        '<text x="130" y="136" text-anchor="middle" font-size="11" letter-spacing="2" fill="#8C8C8C" font-family="sans-serif">RISK SCORE</text>'
        '<text x="30" y="152" text-anchor="middle" font-size="11" fill="#8C8C8C" font-family="sans-serif">0</text>'
        '<text x="230" y="152" text-anchor="middle" font-size="11" fill="#8C8C8C" font-family="sans-serif">1</text>'
        '</svg>'
    )


def key_factors(row):
    """Contribution of each numeric input compared with an average subscriber (Logistic Regression only)."""
    try:
        scaler = pipeline.named_steps["scaler"]
        coefs = pipeline.named_steps["model"].coef_[0]
    except (AttributeError, KeyError):
        return []
    scaled = scaler.transform(row.values)[0]
    out = []
    for col, z, c in zip(saved["columns"], scaled, coefs):
        if col in NUM_LABELS:
            out.append((NUM_LABELS[col], float(z * c)))
    out.sort(key=lambda t: abs(t[1]), reverse=True)
    return out[:3]


def factors_html(items):
    if not items:
        return ""
    biggest = max(abs(v) for _, v in items) or 1.0
    rows = ""
    for name, v in items:
        width = max(6, int(abs(v) / biggest * 100))
        css = "up" if v > 0 else "down"
        text = "▲ raises risk" if v > 0 else "▼ lowers risk"
        rows += (f'<div class="factor"><span class="fname">{name}</span>'
                 f'<div class="bar"><div class="fill {css}" style="width:{width}%"></div></div>'
                 f'<span class="fdir">{text}</span></div>')
    return f'<div class="factors"><div class="label">WHAT IS DRIVING THIS SCORE</div>{rows}</div>'



# ------------------------------------------------------------------ model comparison data
# Numbers come from the project notebook (5-fold CV on training data; test set = 20% hold-out,
# each model at its default 0.5 cut-off). Update these if you re-run the notebook.
DEPLOYED = "Logistic Regression"
# name, cv_auc, cv_std, test_accuracy, test_precision, test_recall, test_f1
MODEL_RESULTS = [
    ("Logistic Regression", 0.721, 0.049, 0.628, 0.226, 0.600, 0.328),
    ("SVM (tuned)",         0.732, None,  0.636, 0.237, 0.629, 0.344),
    ("SVM",                 0.701, 0.038, 0.602, 0.200, 0.543, 0.292),
    ("Naive Bayes",         0.704, 0.045, 0.571, 0.224, 0.743, 0.344),
    ("Random Forest",       0.686, 0.023, 0.805, 0.143, 0.057, 0.082),
    ("XGBoost",             0.669, 0.043, 0.775, 0.311, 0.400, 0.350),
    ("Decision Tree",       0.659, 0.055, 0.593, 0.208, 0.600, 0.309),
    ("KNN",                 0.619, 0.038, 0.628, 0.185, 0.429, 0.259),
]


def auc_chart_html():
    lo, hi = 0.5, 0.8                      # bars start at 0.5 = random guessing
    rows = ""
    for name, auc, sd, *_ in sorted(MODEL_RESULTS, key=lambda r: r[1], reverse=True):
        width = int(max(2, min(100, (auc - lo) / (hi - lo) * 100)))
        dep = " dep" if name == DEPLOYED else ""
        val = f"{auc:.3f}" + (f" ± {sd:.3f}" if sd else "")
        rows += (f'<div class="crow"><span class="cname">{name}</span>'
                 f'<div class="cbar"><div class="cfill{dep}" style="width:{width}%"></div></div>'
                 f'<span class="cval">{val}</span></div>')
    return rows


def recall_precision_html():
    legend = ('<div class="legend"><span class="dot" style="background:#E50914"></span>Recall (churners caught)'
              '<span class="dot" style="background:#B3B3B3"></span>Precision (flags that were right)</div>')
    rows = ""
    for name, _, _, _, pre, rec, _ in sorted(MODEL_RESULTS, key=lambda r: r[5], reverse=True):
        rows += (f'<div class="prow"><span class="cname">{name}</span><div class="pbars">'
                 f'<div class="pbar"><div class="pfill rec" style="width:{rec*100:.0f}%"></div></div>'
                 f'<div class="pbar"><div class="pfill pre" style="width:{pre*100:.0f}%"></div></div></div>'
                 f'<span class="pval">{rec:.2f}<br>{pre:.2f}</span></div>')
    return legend + rows


def table_html():
    cols = [("CV ROC-AUC", 1), ("ACCURACY", 3), ("PRECISION", 4), ("RECALL", 5), ("F1", 6)]
    best = {i: max(r[i] for r in MODEL_RESULTS) for _, i in cols}
    head = "<tr><th>MODEL</th>" + "".join(f"<th>{c}</th>" for c, _ in cols) + "</tr>"
    body = ""
    for r in MODEL_RESULTS:
        tag = '<span class="tag">DEPLOYED</span>' if r[0] == DEPLOYED else ""
        cls = ' class="deployed"' if r[0] == DEPLOYED else ""
        cells = "".join(f'<td class="{"best" if r[i] == best[i] else ""}">{r[i]:.3f}</td>' for _, i in cols)
        body += f"<tr{cls}><td>{r[0]}{tag}</td>{cells}</tr>"
    return f'<table class="cmp">{head}{body}</table>'


# ------------------------------------------------------------------ example profiles
def pick(options, wanted):
    return wanted if wanted in options else options[0]


def set_example(kind):
    if kind == "loyal":
        vals = dict(age=45, tenure=40, watch=70.0, logins=25, satisfaction=5, plan="Premium", device="TV")
    else:
        vals = dict(age=30, tenure=4, watch=6.0, logins=2, satisfaction=1, plan="Basic", device="Mobile")
    vals["plan"] = pick(info["plans"], vals["plan"])
    vals["device"] = pick(info["devices"], vals["device"])
    vals["age"] = int(min(max(vals["age"], ranges["Age"][0]), ranges["Age"][1]))
    vals["tenure"] = int(min(vals["tenure"], ranges["Tenure_Months"][1]))
    vals["watch"] = float(min(vals["watch"], ranges["Watch_Hours"][1]))
    vals["logins"] = int(min(vals["logins"], ranges["Login_Frequency"][1]))
    for k, v in vals.items():
        st.session_state[k] = v


defaults = dict(age=35, tenure=12, watch=40.0, logins=15, satisfaction=3,
                plan=info["plans"][0], device=info["devices"][0])
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ------------------------------------------------------------------ page
st.markdown(
    '<div class="hero"><p class="brand">NETFLIX ANALYTICS</p>'
    '<p class="title">Subscriber <span>Churn Risk</span></p>'
    '<p class="subtitle">Enter a subscriber\'s details to see how likely they are to cancel.</p></div>',
    unsafe_allow_html=True,
)

tab_predict, tab_compare, tab_about = st.tabs(["Predict", "Model comparison", "How it works"])

with tab_predict:
    st.markdown('<div class="label">TRY AN EXAMPLE</div>', unsafe_allow_html=True)
    b1, b2, _ = st.columns([1, 1, 1.4])
    b1.button("😊 Loyal viewer", on_click=set_example, args=("loyal",), use_container_width=True)
    b2.button("😟 At-risk viewer", on_click=set_example, args=("risky",), use_container_width=True)

    with st.container(border=True):
        st.markdown('<div class="label">SUBSCRIBER DETAILS</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            st.number_input("Age", int(ranges["Age"][0]), int(ranges["Age"][1]), key="age")
            st.slider("Tenure (months)", 0, int(ranges["Tenure_Months"][1]), key="tenure")
            st.number_input("Watch hours", 0.0, float(ranges["Watch_Hours"][1]), step=1.0, key="watch")
            st.selectbox("Plan", info["plans"], key="plan")
        with c2:
            st.slider("Login frequency", 0, int(ranges["Login_Frequency"][1]), key="logins")
            st.slider("Satisfaction score", 1, 5, key="satisfaction")
            st.selectbox("Device", info["devices"], key="device")

    if st.button("Check churn risk", type="primary", use_container_width=True):
        row = pd.DataFrame([{
            "Age": st.session_state["age"],
            "Tenure_Months": st.session_state["tenure"],
            "Watch_Hours": st.session_state["watch"],
            "Login_Frequency": st.session_state["logins"],
            "Satisfaction_Score": st.session_state["satisfaction"],
            "Plan": saved["plan_encoder"].transform([st.session_state["plan"]])[0],
            "Device": saved["device_encoder"].transform([st.session_state["device"]])[0],
        }])[saved["columns"]]

        score = float(pipeline.predict_proba(row)[0, 1])
        css_class, title, msg = level_for(score)

        st.markdown(
            f'<div class="result"><div class="gauge">{gauge_svg(score, css_class)}</div>'
            f'<div class="rtext"><span class="pill {css_class}">{css_class.upper()}</span>'
            f'<p class="rtitle">{title}</p><p class="rmsg">{msg}</p></div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(factors_html(key_factors(row)), unsafe_allow_html=True)
        st.markdown(
            '<p class="note">This is a risk score, not an exact probability: the model was trained on balanced data, '
            'so scores run higher than the real churn rate (about 15%). Factors compare this subscriber with an average one.</p>',
            unsafe_allow_html=True,
        )


with tab_compare:
    st.markdown('<div class="label">CROSS-VALIDATED ROC-AUC (HIGHER IS BETTER)</div>', unsafe_allow_html=True)
    st.markdown(auc_chart_html(), unsafe_allow_html=True)
    st.caption("5-fold cross-validation on the training data. Bars start at 0.5, which is random guessing. "
               "The ± is the spread across folds, so the top models are effectively tied.")

    st.markdown('<div class="label">HELD-OUT TEST SET: CHURNERS CAUGHT VS FLAGS THAT WERE RIGHT</div>',
                unsafe_allow_html=True)
    st.markdown(recall_precision_html(), unsafe_allow_html=True)

    st.markdown('<div class="label">ALL METRICS</div>', unsafe_allow_html=True)
    st.markdown(table_html(), unsafe_allow_html=True)
    st.caption("Green = best in that column. Test metrics use each model's 0.5 cut-off; the test set has only "
               "35 churners, so small gaps are noise.")

    st.markdown(
        '<div class="take"><b>Why Logistic Regression is deployed:</b> its cross-validated score is at the top '
        'tier, it is simple to explain, and it gives scores directly. Tuned SVM scores slightly higher, but the '
        'difference is within the fold-to-fold spread. Random Forest has the best accuracy yet catches only 6% of '
        'churners, which shows why accuracy is a poor yardstick when only about 15% of subscribers churn.</div>',
        unsafe_allow_html=True,
    )

with tab_about:
    st.markdown('<div class="label">MODEL</div>', unsafe_allow_html=True)
    st.write(
        "A **Logistic Regression** model trained on about 1,150 Netflix subscribers with a known churn status "
        "(about 15% churned). Churners were oversampled during training, inputs are scaled, "
        f"and a score of **{threshold:.2f} or higher** is flagged as high risk."
    )
    st.markdown('<div class="label">HELD-OUT TEST PERFORMANCE</div>', unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    m1.metric("ROC-AUC", "0.67")
    m2.metric("Recall", "0.60")
    m3.metric("Precision", "0.23")
    st.info("The model catches about 6 in 10 churners, but most customers it flags will not churn. "
            "The dataset has limited predictive signal, so treat the score as a rough risk indicator "
            "for demonstration, not a reliable prediction.")
    st.markdown('<div class="label">BUILT WITH</div>', unsafe_allow_html=True)
    st.write("Python · pandas · scikit-learn · imbalanced-learn · Streamlit")