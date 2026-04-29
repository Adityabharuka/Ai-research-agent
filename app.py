# app.py

import streamlit as st
from agent import generate_report
from fpdf import FPDF

# -------------------------------
# PDF FUNCTION
# -------------------------------
def create_pdf(text):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Replace unsupported characters
    clean_text = text.encode("latin-1", "replace").decode("latin-1")

    for line in clean_text.split("\n"):
        pdf.multi_cell(0, 10, line)

    return pdf.output(dest="S").encode("latin-1")


# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="AI Research Agent", layout="wide")

# -------------------------------
# SIDEBAR
# -------------------------------
st.sidebar.title("⚙️ Settings")
st.sidebar.markdown("Customize your report generation")

tone = st.sidebar.selectbox(
    "Select Tone",
    ["Professional", "Simple", "Detailed"]
)

# -------------------------------
# TITLE
# -------------------------------
st.markdown(
    "<h1 style='text-align: center;'>📊 AI Research & Report Generator</h1>",
    unsafe_allow_html=True
)

st.markdown("---")

# -------------------------------
# INPUT SECTION
# -------------------------------
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    topic = st.text_input("Enter a topic:", placeholder="e.g. AI in Healthcare")
    generate = st.button("🚀 Generate Report")

st.markdown("---")

# -------------------------------
# OUTPUT SECTION
# -------------------------------
if generate:
    if topic:
        with st.spinner("🔍 Generating your report..."):
            result = generate_report(topic)

        st.success("✅ Report Generated Successfully!")

        st.markdown("## 📄 Generated Report")

        # Styled output box
        st.markdown(
            f"""
            <div style="
                background-color:#1e1e1e;
                padding:20px;
                border-radius:10px;
                border:1px solid #333;
                font-size:16px;
                line-height:1.6;
            ">
            {result}
            </div>
            """,
            unsafe_allow_html=True
        )

        # -------------------------------
        # PDF DOWNLOAD
        # -------------------------------
        pdf_file = create_pdf(result)

        st.download_button(
            label="📥 Download Report as PDF",
            data=pdf_file,
            file_name="AI_Report.pdf",
            mime="application/pdf"
        )

    else:
        st.warning("⚠️ Please enter a topic")