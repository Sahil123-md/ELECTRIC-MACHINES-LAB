# Electric Machines and Instruments Virtual Lab

A Streamlit multipage virtual lab for electrical machines and measurement instruments.

## Features
- Multipage structure:
  - `Home` (login and overview)
  - `Machines Lab`
  - `Instruments Lab`
  - `Quiz and Report`
- Student login/profile (Name, Roll No, Department, Institution)
- Save experiment results to report log
- Viva quiz section
- Downloadable PDF report from saved readings

## Machines Lab Experiments
- DC Shunt Motor speed control
- Induction Motor torque-slip / torque-speed
- Transformer OC/SC, efficiency and regulation
- Synchronous Generator voltage regulation

## Instruments Lab Experiments
- CRO waveform measurement
- Wattmeter and two-wattmeter method
- CT/PT ratio and error study
- Wheatstone bridge
- Single-phase energy meter
- Maxwell bridge
- Schering bridge

## Project Structure
```text
app.py
lab_common.py
pages/
  1_Machines_Lab.py
  2_Instruments_Lab.py
  3_Quiz_and_Report.py
requirements.txt
```

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push this folder to GitHub.
2. Create a new Streamlit app.
3. Select `app.py` as the entry point.
4. Streamlit will install dependencies from `requirements.txt`.
