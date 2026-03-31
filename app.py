import streamlit as st

from lab_common import apply_style, render_sidebar_profile_form, show_profile_card

st.set_page_config(
    page_title="Electric Machines and Instruments Virtual Lab",
    page_icon=":zap:",
    layout="wide",
)

apply_style()
render_sidebar_profile_form()

st.title("Electric Machines and Instruments Virtual Lab")
st.caption("Multipage virtual lab with student login, simulations, quiz, and PDF report")

profile = st.session_state.get("student_profile")
if profile:
    show_profile_card(profile)
else:
    st.info("Fill Student Login from sidebar to unlock all lab pages.")

c1, c2, c3 = st.columns(3)
c1.metric("Lab Sections", "3")
c2.metric("Experiments", "11")
c3.metric("Export", "PDF Report")

st.markdown(
    """
    <div class="lab-card">
    <b>How to use</b><br>
    1. Save your student profile from sidebar.<br>
    2. Open pages from left navigation: <b>Machines Lab</b>, <b>Instruments Lab</b>, <b>Quiz and Report</b>.<br>
    3. In each experiment, click <b>Save Result</b> to add readings into report log.<br>
    4. Generate downloadable PDF from <b>Quiz and Report</b> page.
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader("Included Experiments")
for item in [
    "DC Shunt Motor Speed Control",
    "Three-Phase Induction Motor Torque-Slip",
    "Transformer OC/SC and Efficiency",
    "Synchronous Generator Regulation",
    "CRO Waveform Measurement",
    "Wattmeter and 2-Wattmeter Method",
    "CT/PT Ratio and Error Study",
    "Wheatstone Bridge",
    "Single-Phase Energy Meter",
    "Maxwell Bridge",
    "Schering Bridge",
]:
    st.markdown(f"- {item}")
