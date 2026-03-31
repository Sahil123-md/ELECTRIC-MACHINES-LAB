from __future__ import annotations

import io
from datetime import datetime
from typing import Dict, Optional

import streamlit as st

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas
except Exception:
    A4 = None
    canvas = None


def apply_style() -> None:
    st.markdown(
        """
        <style>
            :root {
                --bg1: #f4f7fb;
                --bg2: #e8f2ff;
                --card: #ffffff;
                --accent: #0f4c81;
                --text: #10223a;
            }
            .stApp {
                background: linear-gradient(135deg, var(--bg1), var(--bg2));
                color: var(--text);
            }
            .lab-card {
                background: var(--card);
                border-radius: 14px;
                padding: 14px;
                border: 1px solid #d9e6f7;
                box-shadow: 0 6px 20px rgba(16, 34, 58, 0.06);
                margin-bottom: 12px;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar_profile_form() -> None:
    st.sidebar.markdown("### Student Login")
    current = st.session_state.get("student_profile", {})

    with st.sidebar.form("student_profile_form", clear_on_submit=False):
        name = st.text_input("Name", value=current.get("name", ""))
        roll_no = st.text_input("Roll No", value=current.get("roll_no", ""))
        department = st.text_input("Department", value=current.get("department", "EEE"))
        institution = st.text_input("Institution", value=current.get("institution", ""))
        submitted = st.form_submit_button("Save Profile")

    if submitted:
        if not (name.strip() and roll_no.strip() and institution.strip()):
            st.sidebar.error("Name, Roll No, and Institution are required.")
        else:
            st.session_state["student_profile"] = {
                "name": name.strip(),
                "roll_no": roll_no.strip(),
                "department": department.strip() or "EEE",
                "institution": institution.strip(),
            }
            st.sidebar.success("Profile saved.")

    if st.session_state.get("student_profile"):
        if st.sidebar.button("Clear Profile"):
            st.session_state.pop("student_profile", None)
            st.rerun()


def require_profile() -> Dict[str, str]:
    profile = st.session_state.get("student_profile")
    if not profile:
        st.warning("Please fill and save Student Login from sidebar to access this page.")
        st.stop()
    return profile


def show_profile_card(profile: Dict[str, str]) -> None:
    st.markdown(
        (
            "<div class='lab-card'><b>Student:</b> {name}<br>"
            "<b>Roll No:</b> {roll}<br><b>Department:</b> {dept}<br>"
            "<b>Institution:</b> {inst}</div>"
        ).format(
            name=profile.get("name", "-"),
            roll=profile.get("roll_no", "-"),
            dept=profile.get("department", "-"),
            inst=profile.get("institution", "-"),
        ),
        unsafe_allow_html=True,
    )


def append_record(section: str, experiment: str, metrics: Dict[str, str]) -> None:
    entries = st.session_state.setdefault("lab_records", [])
    entries.append(
        {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "section": section,
            "experiment": experiment,
            "metrics": metrics,
        }
    )


def get_records() -> list:
    return st.session_state.get("lab_records", [])


def create_pdf_report(
    profile: Dict[str, str],
    experiment: str,
    section: str,
    metrics: Dict[str, str],
    observations: str,
    quiz_score: Optional[str] = None,
) -> bytes:
    if canvas is None or A4 is None:
        raise RuntimeError("PDF generation requires reportlab. Install dependencies from requirements.txt.")

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 48
    c.setFont("Helvetica-Bold", 15)
    c.drawString(40, y, "Virtual Lab Report")

    y -= 24
    c.setFont("Helvetica", 10)
    c.drawString(40, y, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    y -= 24
    c.setFont("Helvetica-Bold", 11)
    c.drawString(40, y, "Student Details")
    y -= 16
    c.setFont("Helvetica", 10)
    c.drawString(40, y, f"Name: {profile.get('name', '-')}")
    y -= 14
    c.drawString(40, y, f"Roll No: {profile.get('roll_no', '-')}")
    y -= 14
    c.drawString(40, y, f"Department: {profile.get('department', '-')}")
    y -= 14
    c.drawString(40, y, f"Institution: {profile.get('institution', '-')}")

    y -= 24
    c.setFont("Helvetica-Bold", 11)
    c.drawString(40, y, "Experiment")
    y -= 16
    c.setFont("Helvetica", 10)
    c.drawString(40, y, f"Section: {section}")
    y -= 14
    c.drawString(40, y, f"Title: {experiment}")

    y -= 22
    c.setFont("Helvetica-Bold", 11)
    c.drawString(40, y, "Recorded Metrics")
    y -= 16
    c.setFont("Helvetica", 10)
    for key, value in metrics.items():
        if y < 80:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 10)
        c.drawString(40, y, f"- {key}: {value}")
        y -= 14

    y -= 10
    c.setFont("Helvetica-Bold", 11)
    c.drawString(40, y, "Observations")
    y -= 16
    c.setFont("Helvetica", 10)
    for line in (observations or "No observations provided.").splitlines() or ["No observations provided."]:
        text = line.strip() or ""
        while len(text) > 100:
            c.drawString(40, y, text[:100])
            text = text[100:]
            y -= 14
            if y < 80:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 10)
        c.drawString(40, y, text)
        y -= 14
        if y < 80:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 10)

    if quiz_score:
        y -= 10
        c.setFont("Helvetica-Bold", 11)
        c.drawString(40, y, f"Quiz Score: {quiz_score}")

    c.showPage()
    c.save()
    return buffer.getvalue()
