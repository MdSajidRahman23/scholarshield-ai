import json
import pandas as pd
import streamlit as st
from scam_detector import calculate_risk, explain_score


st.set_page_config(
    page_title="ScholarShield AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ ScholarShield AI")
st.subheader("Scholarship, Internship & Job Scam Risk Checker")

st.write(
    "Paste a scholarship, internship, or job post and get a scam-risk score with red flags and safe actions. "
    "This tool is designed for students who often see fake opportunities online."
)

with open("sample_posts.json", "r", encoding="utf-8") as file:
    samples = json.load(file)

sample_titles = ["Write/paste my own post"] + [item["title"] for item in samples]

selected = st.selectbox("Choose a sample or paste your own text", sample_titles)

if selected == "Write/paste my own post":
    default_text = ""
else:
    default_text = next(item["text"] for item in samples if item["title"] == selected)

post_text = st.text_area(
    "Paste opportunity post/message here",
    value=default_text,
    height=220,
    placeholder="Paste a scholarship, internship, job offer, WhatsApp message, or Facebook post..."
)

analyze_button = st.button("Analyze Risk", type="primary")

if analyze_button:
    if not post_text.strip():
        st.warning("Please paste some text first.")
    else:
        result = calculate_risk(post_text)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Risk Score", f"{result.score}/100")

        with col2:
            st.metric("Risk Level", result.level)

        with col3:
            if result.level == "High Risk":
                st.error("Be careful")
            elif result.level == "Medium Risk":
                st.warning("Verify first")
            else:
                st.success("Lower risk")

        st.markdown("### Why this score?")
        st.write(explain_score(result))

        st.markdown("### Red Flags Detected")
        for flag in result.red_flags:
            st.write(f"🚩 {flag}")

        st.markdown("### Safe Actions")
        for action in result.safe_actions:
            st.write(f"✅ {action}")

        report_data = {
            "risk_score": result.score,
            "risk_level": result.level,
            "red_flags": result.red_flags,
            "safe_actions": result.safe_actions
        }

        st.download_button(
            label="Download Risk Report",
            data=json.dumps(report_data, indent=2),
            file_name="scholarshield_risk_report.json",
            mime="application/json"
        )

st.markdown("---")
st.markdown("### Batch Check Demo")

uploaded_csv = st.file_uploader(
    "Upload a CSV file with a column named 'text' to analyze multiple posts",
    type=["csv"]
)

if uploaded_csv is not None:
    df = pd.read_csv(uploaded_csv)

    if "text" not in df.columns:
        st.error("CSV must contain a column named 'text'.")
    else:
        results = []

        for text in df["text"].fillna(""):
            result = calculate_risk(str(text))
            results.append({
                "text": text,
                "risk_score": result.score,
                "risk_level": result.level,
                "red_flags": " | ".join(result.red_flags)
            })

        output_df = pd.DataFrame(results)
        st.dataframe(output_df, use_container_width=True)

        st.download_button(
            label="Download Batch Result CSV",
            data=output_df.to_csv(index=False),
            file_name="batch_risk_results.csv",
            mime="text/csv"
        )

st.caption("Built with Python, Streamlit, Pandas, and rule-based NLP. No paid API needed.")
