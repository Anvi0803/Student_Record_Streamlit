import html
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------------------------------------------------
# 1. PAGE CONFIGURATION AND DESIGN
# ---------------------------------------------------------
# Streamlit page configuration must be the first Streamlit command.
st.set_page_config(
    page_title="Student Record & Performance Analytics",
    page_icon="🎓",
    layout="wide"
)

# Final Lavender & Rose colour palette
PRIMARY = "#6D597A"       # Main headings
LAVENDER = "#9B72AA"      # Lavender chart accent
ROSE = "#B56576"          # Dusty rose / summary accent
BLUSH = "#D98BA0"         # Soft rose chart accent
PEACH = "#F2CC8F"         # Warm chart accent
APP_BG = "#E8CDD7"        # Main application background
SIDEBAR_BG = "#F0EAF5"    # Sidebar background
PERSONAL_BG = "#EAE1F0"   # Personal and academic section
SUBJECT_BG = "#F3DCE4"    # Subject marks section
INPUT_BG = "#FFFFFF"      # Input backgrounds
DARK_PLUM = "#493B50"     # Text and subtle dark accents
BUTTON_BG = "#765783"     # Submit button

DATA_FILE = Path(__file__).parent / "student_records.csv"

# Typography:
# Plus Jakarta Sans = titles and headings (clean, modern sans-serif)
# Inter             = body text, labels, inputs, buttons, tables, metrics, charts
BODY_FONT = "Inter, sans-serif"
HEADING_FONT = "Plus Jakarta Sans, Inter, sans-serif"

# IMPORTANT (icon fix): the CSS below only targets text elements (p, li,
# label, input, button, headings...) and never <span> or icon elements, so
# Streamlit's Material Symbols icon font (sidebar arrows etc.) is untouched.
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

    /* ============ Typography (text elements only, never icons) ============ */
    html, body, .stApp,
    .stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea, .stApp button,
    [data-testid="stMarkdownContainer"],
    [data-testid="stWidgetLabel"],
    [data-testid="stCaptionContainer"],
    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"],
    [data-baseweb="select"] div,
    [data-baseweb="popover"] li,
    [data-baseweb="popover"] div[role="option"] {
        font-family: 'Inter', sans-serif !important;
    }

    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6 {
        font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
        color: #5B4668 !important;
        letter-spacing: -0.3px;
    }
    .stApp h1 { font-size: 34px !important; font-weight: 800 !important; line-height: 1.2 !important; padding-bottom: 0.2rem !important; }
    .stApp h2 { font-size: 24px !important; font-weight: 700 !important; }
    .stApp h3 { font-size: 20px !important; font-weight: 700 !important; }
    .stApp h4 { font-size: 17px !important; font-weight: 700 !important; }

    /* ============ Application background and layout ============ */
    .stApp {
        background:
            radial-gradient(900px 500px at 100% 0%, rgba(155, 114, 170, 0.20), transparent 60%),
            radial-gradient(800px 500px at 0% 100%, rgba(217, 139, 160, 0.22), transparent 60%),
            linear-gradient(160deg, #F4E6EC 0%, #E8CDD7 50%, #E2D3EC 100%);
        background-attachment: fixed;
        color: #493B50;
    }
    [data-testid="stHeader"] { background: transparent !important; }
    [data-testid="stHeader"] button, [data-testid="stHeader"] svg { color: #493B50 !important; }
    .block-container { padding-top: 2.6rem; padding-bottom: 3.5rem; max-width: 1280px; }

    /* Page title: accent underline + muted intro text */
    .block-container h1::after {
        content: ""; display: block; width: 64px; height: 5px; margin-top: 10px;
        border-radius: 999px;
        background: linear-gradient(90deg, #B56576, #9B72AA);
    }
    .eyebrow {
        display: inline-block;
        font-size: 12px; font-weight: 700; letter-spacing: 1.6px; text-transform: uppercase;
        color: #765783;
        background: rgba(255, 255, 255, 0.55);
        border: 1px solid rgba(118, 87, 131, 0.28);
        padding: 5px 14px; border-radius: 999px; margin-bottom: 4px;
    }

    /* Body text, labels and captions */
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li {
        font-size: 15px; line-height: 1.65; color: #493B50;
    }
    [data-testid="stWidgetLabel"] p, label p {
        font-size: 14px !important; font-weight: 600 !important; color: #493B50 !important;
        letter-spacing: 0.1px;
    }
    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p {
        font-size: 14px !important; color: #6D597A !important; font-weight: 400 !important;
    }

    /* Section sub-headings get a small accent bar */
    .block-container h4 {
        border-left: 4px solid #B56576; padding-left: 12px !important; margin-top: 0.4rem;
    }

    /* ============ Sidebar: deep plum navigation panel ============ */
    [data-testid="stSidebar"] {
        background: linear-gradient(185deg, #54406A 0%, #3F3150 55%, #342843 100%);
        border-right: none;
        box-shadow: 6px 0 28px rgba(52, 40, 67, 0.22);
    }
    [data-testid="stSidebar"] > div:first-child { background: transparent; }
    .stApp [data-testid="stSidebar"] h1 {
        color: #FFFFFF !important; font-size: 23px !important; font-weight: 800 !important;
    }
    .stApp [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p,
    .stApp [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: #CDBBDA !important; font-size: 13px !important;
    }
    .stApp [data-testid="stSidebar"] hr {
        border: none !important; height: 1px !important;
        background: rgba(255, 255, 255, 0.14) !important; margin: 1rem 0 !important;
    }
    .stApp [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
        font-size: 11px !important; font-weight: 700 !important;
        letter-spacing: 1.6px; text-transform: uppercase; color: #BCA6CC !important;
    }
    [data-testid="stSidebar"] [role="radiogroup"] { gap: 6px; }
    [data-testid="stSidebar"] [role="radiogroup"] label {
        border-radius: 12px; padding: 11px 14px; width: 100%;
        border: 1px solid transparent;
        transition: background-color 0.18s ease, border-color 0.18s ease, transform 0.18s ease;
    }
    /* Hide the radio dot: the highlighted pill shows the active page */
    [data-testid="stSidebar"] [role="radiogroup"] label[data-baseweb="radio"] > div:first-child { display: none; }
    [data-testid="stSidebar"] label[data-testid="stRadioOption"] > div > div:first-child:not([data-testid="stMarkdownContainer"]) { display: none; }
    .stApp [data-testid="stSidebar"] [role="radiogroup"] label p {
        font-size: 14.5px !important; font-weight: 500 !important; color: #E9DEF1 !important;
    }
    [data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background-color: rgba(255, 255, 255, 0.09); transform: translateX(2px);
    }
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
        background: linear-gradient(135deg, #B56576 0%, #9B72AA 100%);
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.22);
    }
    .stApp [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p {
        font-weight: 700 !important; color: #FFFFFF !important;
    }
    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stSidebarCollapseButton"] button span,
    [data-testid="stSidebarCollapseButton"] svg { color: #E9DEF1 !important; }

    /* ============ Inputs: white, rounded, soft lavender border ============ */
    [data-baseweb="input"], [data-baseweb="base-input"], [data-baseweb="textarea"] {
        background-color: #FFFFFF !important;
        border-radius: 12px !important;
    }
    [data-baseweb="input"] {
        border: 1px solid #D5C2E0 !important;
        min-height: 46px;
        transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }
    [data-baseweb="input"]:hover, [data-baseweb="select"] > div:hover { border-color: #B79BC7 !important; }
    [data-baseweb="input"]:focus-within, [data-baseweb="select"] > div:focus-within {
        border-color: #765783 !important;
        box-shadow: 0 0 0 3px rgba(118, 87, 131, 0.18) !important;
    }
    [data-baseweb="input"] > div { background-color: #FFFFFF !important; }
    input, textarea, [data-testid="stNumberInput"] input {
        background-color: #FFFFFF !important;
        color: #493B50 !important;
        font-size: 15px !important;
        -webkit-text-fill-color: #493B50 !important;
    }
    input::placeholder, textarea::placeholder {
        color: #9A86A0 !important;
        -webkit-text-fill-color: #9A86A0 !important;
        opacity: 1;
    }
    [data-testid="InputInstructions"] { color: #6D597A !important; }

    /* Number input +/- steppers */
    [data-testid="stNumberInputStepUp"], [data-testid="stNumberInputStepDown"],
    [data-testid="stNumberInput"] button {
        background-color: #F3EDF8 !important;
        color: #493B50 !important;
        border: none !important;
    }
    [data-testid="stNumberInput"] button:hover { background-color: #E3D6EE !important; }
    [data-testid="stNumberInput"] button svg { fill: #493B50 !important; color: #493B50 !important; }

    /* ============ Dropdowns (BaseWeb select): fully light control ============ */
    [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 1px solid #D5C2E0 !important;
        border-radius: 12px !important;
        min-height: 46px;
        transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }
    [data-baseweb="select"] div {
        background-color: #FFFFFF !important;
        color: #493B50 !important;
        font-size: 15px;
    }
    [data-baseweb="select"] svg {
        fill: #765783 !important;
        color: #765783 !important;
        width: 20px; height: 20px;
    }
    [data-baseweb="popover"] > div,
    [data-baseweb="popover"] [data-baseweb="menu"],
    [data-baseweb="popover"] ul {
        background-color: #FFFFFF !important;
        border-radius: 12px !important;
    }
    [data-baseweb="popover"] > div { box-shadow: 0 12px 32px rgba(73, 59, 80, 0.18) !important; }
    [data-baseweb="popover"] li, [data-baseweb="popover"] div[role="option"] {
        background-color: #FFFFFF !important;
        color: #493B50 !important;
        font-size: 15px !important;
    }
    [data-baseweb="popover"] li:hover,
    [data-baseweb="popover"] li[aria-selected="true"],
    [data-baseweb="popover"] div[role="option"]:hover,
    [data-baseweb="popover"] div[role="option"][aria-selected="true"] {
        background-color: #F1E9F7 !important;
    }

    /* Slider */
    [data-testid="stSlider"] [role="slider"] {
        background-color: #765783 !important;
        box-shadow: 0 0 0 4px rgba(118, 87, 131, 0.2) !important;
    }
    /* Newer Streamlit: recolour the default red slider track to lavender */
    [data-testid="stSlider"] [data-orientation="horizontal"] > div:first-child {
        filter: hue-rotate(320deg) saturate(0.8);
    }
    [data-testid="stSliderThumbValue"] { color: #765783 !important; font-weight: 700 !important; }
    [data-testid="stSliderTickBarMin"], [data-testid="stSliderTickBarMax"] { color: #6D597A !important; }

    /* ============ Buttons ============ */
    div.stButton > button,
    div.stFormSubmitButton > button,
    [data-testid="stDownloadButton"] button {
        background: linear-gradient(135deg, #8A63A0 0%, #6B4C7C 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        min-height: 48px;
        padding: 0.5rem 1.5rem !important;
        box-shadow: 0 6px 16px rgba(107, 76, 124, 0.28);
        transition: transform 0.15s ease, box-shadow 0.15s ease, filter 0.15s ease;
    }
    div.stButton > button p,
    div.stFormSubmitButton > button p,
    [data-testid="stDownloadButton"] button p {
        color: #FFFFFF !important;
        font-size: 15px !important;
        font-weight: 700 !important;
        letter-spacing: 0.2px;
    }
    div.stButton > button:hover,
    div.stFormSubmitButton > button:hover,
    [data-testid="stDownloadButton"] button:hover {
        background: linear-gradient(135deg, #9A70B0 0%, #5A3F6B 100%) !important;
        color: #FFFFFF !important;
        transform: translateY(-1px);
        box-shadow: 0 10px 22px rgba(107, 76, 124, 0.34);
    }
    div.stButton > button:active,
    div.stFormSubmitButton > button:active { transform: translateY(0); }

    /* ============ Form surface and coloured sections ============ */
    [data-testid="stForm"] {
        background-color: rgba(255, 255, 255, 0.55);
        border: 1px solid rgba(255, 255, 255, 0.8);
        border-radius: 20px;
        padding: 24px;
        box-shadow: 0 10px 30px rgba(73, 59, 80, 0.09);
        backdrop-filter: blur(6px);
    }
    .st-key-personal_section {
        background: linear-gradient(180deg, #F1E9F7 0%, #E8DCF1 100%);
        border: 1px solid #D9C8E6;
        border-left: 6px solid #9B72AA;
        border-radius: 16px;
        padding: 20px 24px 10px 24px;
        box-shadow: 0 4px 14px rgba(73, 59, 80, 0.07);
    }
    .st-key-subject_section {
        background: linear-gradient(180deg, #FBE9EF 0%, #F3D9E2 100%);
        border: 1px solid #E8C6D3;
        border-left: 6px solid #B56576;
        border-radius: 16px;
        padding: 20px 24px 10px 24px;
        box-shadow: 0 4px 14px rgba(73, 59, 80, 0.07);
    }

    /* Current Record Summary banner: rose-to-plum gradient, white text */
    .st-key-summary_banner {
        background: linear-gradient(120deg, #B56576 0%, #94598A 55%, #6D597A 100%);
        border: none;
        border-radius: 20px;
        padding: 22px 26px;
        box-shadow: 0 12px 28px rgba(109, 89, 122, 0.30);
    }
    .st-key-summary_banner * { color: #FFFFFF !important; }
    .st-key-summary_banner h3 { font-size: 22px !important; }
    .st-key-summary_banner [data-testid="stMetric"] {
        background-color: rgba(255, 255, 255, 0.16);
        border: 1px solid rgba(255, 255, 255, 0.38);
        box-shadow: none;
    }
    .st-key-summary_banner [data-testid="stMetric"]::before { display: none; }

    /* ============ Metric cards ============ */
    [data-testid="stMetric"] {
        position: relative; overflow: hidden;
        background-color: #FFFFFF;
        border: 1px solid #EBD9E3;
        padding: 20px 22px 16px 22px;
        border-radius: 16px;
        box-shadow: 0 6px 18px rgba(73, 59, 80, 0.08);
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }
    [data-testid="stMetric"]:hover { transform: translateY(-2px); box-shadow: 0 12px 26px rgba(73, 59, 80, 0.13); }
    [data-testid="stMetric"]::before {
        content: ""; position: absolute; left: 0; top: 0; right: 0; height: 5px;
        background: linear-gradient(90deg, #B56576, #9B72AA);
    }
    [data-testid="stMetricLabel"] p {
        font-size: 12.5px !important; font-weight: 700 !important; color: #7C6786 !important;
        text-transform: uppercase; letter-spacing: 0.9px;
    }
    [data-testid="stMetricValue"] {
        font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
        font-size: 32px !important; font-weight: 800 !important; color: #493B50 !important;
    }

    /* ============ Alerts ============ */
    [data-testid="stAlertContainer"],
    [data-testid="stAlert"] [data-baseweb="notification"] {
        background-color: rgba(255, 255, 255, 0.85) !important;
        border: 1px solid #DCC6D4 !important;
        border-left: 5px solid #9B72AA !important;
        border-radius: 14px !important;
        box-shadow: 0 4px 12px rgba(73, 59, 80, 0.06);
    }
    [data-testid="stAlertContainer"] p { color: #493B50 !important; font-size: 15px !important; }

    /* ============ Charts ============ */
    [data-testid="stPlotlyChart"] {
        background-color: #FFFFFF;
        border: 1px solid #EBD9E3;
        border-radius: 18px;
        padding: 8px;
        box-shadow: 0 8px 22px rgba(73, 59, 80, 0.08);
        overflow: hidden;
        transition: box-shadow 0.18s ease;
    }
    [data-testid="stPlotlyChart"]:hover { box-shadow: 0 14px 30px rgba(73, 59, 80, 0.14); }

    /* ============ Light HTML tables (Current Record Summary / All Records) ============ */
    .table-wrap {
        overflow-x: auto;            /* horizontal scrolling for many columns */
        overflow-y: auto;
        max-height: 480px;
        background-color: #FFFFFF;
        border: 1px solid #EBD9E3;
        border-radius: 16px;
        box-shadow: 0 8px 22px rgba(73, 59, 80, 0.08);
        margin-bottom: 10px;
        scrollbar-width: thin;
        scrollbar-color: #CDB4DA transparent;
    }
    .record-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        font-family: 'Inter', sans-serif;
        font-size: 12pt;
        color: #493B50;
    }
    .record-table th {
        position: sticky; top: 0; z-index: 1;
        background: linear-gradient(180deg, #EBDDF3 0%, #E0CEEB 100%);
        color: #4A3A58 !important;
        font-size: 11pt;
        font-weight: 700;
        letter-spacing: 0.3px;
        text-align: left;
        padding: 13px 18px;
        white-space: nowrap;
        border-bottom: 2px solid #C9ACD9;
    }
    .record-table td {
        background-color: #FFFFFF;
        color: #493B50 !important;
        padding: 11px 18px;
        white-space: nowrap;
        border-bottom: 1px solid #F3E6EE;
        transition: background-color 0.12s ease;
    }
    .record-table tr:nth-child(even) td { background-color: #FCF7FA; }
    .record-table tr:hover td { background-color: #F3EAF8; }
    .record-table tbody tr:last-child td { border-bottom: none; }
    .record-table th.num, .record-table td.num { text-align: right; font-variant-numeric: tabular-nums; }
    .record-table td.empty { text-align: center; color: #6D597A !important; padding: 26px; }

    /* Grade badges (colours match the Grade Distribution chart) */
    .grade-badge {
        display: inline-block; min-width: 38px; text-align: center;
        padding: 3px 12px; border-radius: 999px;
        font-size: 11pt; font-weight: 700; letter-spacing: 0.2px;
    }
    .grade-badge.g-aplus { background: #6D597A; color: #FFFFFF !important; }
    .grade-badge.g-a     { background: #9B72AA; color: #FFFFFF !important; }
    .grade-badge.g-b     { background: #B56576; color: #FFFFFF !important; }
    .grade-badge.g-c     { background: #D98BA0; color: #3B2A40 !important; }
    .grade-badge.g-d     { background: #F2CC8F; color: #4A3A2A !important; }
    .grade-badge.g-f     { background: #C9B6D3; color: #3B2A40 !important; }

    /* Divider */
    .stApp hr {
        border: none !important; height: 1px !important; margin: 1.8rem 0 !important;
        background: linear-gradient(90deg, transparent, #C7A6BA 20%, #C7A6BA 80%, transparent) !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# 2. DATAFRAME AND DATA STORAGE FUNCTIONS
# ---------------------------------------------------------
COLUMNS = [
    "Student ID", "Student Name", "Course", "Semester",
    "Attendance (%)", "Python Marks", "DBMS Marks", "Statistics Marks",
    "Total Marks", "Average Marks", "Grade"
]
SUBJECT_COLUMNS = ["Python Marks", "DBMS Marks", "Statistics Marks"]
NUMERIC_COLUMNS = [
    "Semester", "Attendance (%)", "Python Marks", "DBMS Marks",
    "Statistics Marks", "Total Marks", "Average Marks"
]
GRADE_ORDER = ["A+", "A", "B", "C", "D", "F"]


def empty_dataframe():
    """Return an empty DataFrame with the required columns."""
    return pd.DataFrame(columns=COLUMNS)


def load_data():
    """Load student records from the CSV file, if it exists."""
    if DATA_FILE.exists():
        try:
            data = pd.read_csv(DATA_FILE, dtype={"Student ID": str})
            for column in COLUMNS:
                if column not in data.columns:
                    data[column] = None
            data = data[COLUMNS]

            for column in NUMERIC_COLUMNS:
                data[column] = pd.to_numeric(data[column], errors="coerce")

            for column in ["Student ID", "Student Name", "Course", "Grade"]:
                data[column] = data[column].fillna("").astype(str)
            return data
        except (pd.errors.EmptyDataError, pd.errors.ParserError):
            return empty_dataframe()
    return empty_dataframe()


def save_data(data):
    """Save the current DataFrame to the CSV file."""
    data.to_csv(DATA_FILE, index=False)


def calculate_grade(average):
    """Assign a grade based on the student's average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    return "F"


def prepare_record(student_id, name, course, semester, attendance,
                   python_marks, dbms_marks, statistics_marks):
    """Calculate total, average and grade for one student."""
    total = python_marks + dbms_marks + statistics_marks
    average = round(total / 3, 2)
    return {
        "Student ID": student_id.strip(),
        "Student Name": name.strip(),
        "Course": course,
        "Semester": semester,
        "Attendance (%)": attendance,
        "Python Marks": python_marks,
        "DBMS Marks": dbms_marks,
        "Statistics Marks": statistics_marks,
        "Total Marks": total,
        "Average Marks": average,
        "Grade": calculate_grade(average)
    }


# ---------------------------------------------------------
# 2B. UI HELPER FUNCTIONS
# ---------------------------------------------------------
def safe_int(value, default=None):
    """Convert a stored value to int; return `default` if it is missing/NaN."""
    if value is None or pd.isna(value):
        return default
    return int(value)


def marks_input(label, key, value=None):
    """Marks field (0-100). Empty with a placeholder unless `value` is given.

    An empty field returns None, so a missing mark is never treated as 0.
    """
    try:
        return st.number_input(
            label, min_value=0, max_value=100, value=value, step=1,
            placeholder="Enter marks", key=key
        )
    except TypeError:
        # Very old Streamlit versions without the `placeholder` argument.
        return st.number_input(
            label, min_value=0, max_value=100, value=value, step=1, key=key
        )


def section_container(key):
    """Keyed container (gets a CSS class `st-key-<key>` for section colours)."""
    try:
        return st.container(key=key)
    except TypeError:
        return st.container()


def flash(message, level="success"):
    """Remember a message so it survives st.rerun() and is shown once."""
    st.session_state["flash_message"] = (level, message)


def show_flash():
    """Display and clear a pending flash message, if any."""
    pending = st.session_state.pop("flash_message", None)
    if pending:
        getattr(st, pending[0])(pending[1])


def format_cell(column, value):
    """Format one table cell as safe, display-ready HTML text."""
    if value is None or (not isinstance(value, str) and pd.isna(value)) or value == "":
        return ""
    if column in NUMERIC_COLUMNS:
        number = float(value)
        if column == "Average Marks":
            return f"{number:.2f}"
        return f"{number:.0f}" if number.is_integer() else f"{number:.2f}"
    if column == "Grade":
        grade_class = {"A+": "g-aplus", "A": "g-a", "B": "g-b",
                       "C": "g-c", "D": "g-d", "F": "g-f"}.get(str(value))
        if grade_class:
            return f'<span class="grade-badge {grade_class}">{html.escape(str(value))}</span>'
    # Escape user-entered text; "$" is escaped so it is never read as LaTeX.
    return html.escape(str(value)).replace("$", "&#36;")


def page_eyebrow(text):
    """Small label shown above each page title (purely visual)."""
    st.markdown(f'<div class="eyebrow">{html.escape(text)}</div>',
                unsafe_allow_html=True)


def render_table(data):
    """Render a DataFrame as a light, scrollable table.

    st.dataframe() draws on a canvas (Glide Data Grid), which follows
    Streamlit's theme and ignores page CSS, so it can stay dark. A plain
    HTML table gives guaranteed light colours, 12 pt text and a
    highlighted header row.
    """
    columns = list(data.columns)
    header = "".join(
        f'<th class="{"num" if c in NUMERIC_COLUMNS else ""}">{html.escape(c)}</th>'
        for c in columns
    )
    if data.empty:
        body = f'<tr><td class="empty" colspan="{len(columns)}">No records to display.</td></tr>'
    else:
        body = "".join(
            "<tr>" + "".join(
                f'<td class="{"num" if c in NUMERIC_COLUMNS else ""}">{format_cell(c, v)}</td>'
                for c, v in zip(columns, row)
            ) + "</tr>"
            for row in data.itertuples(index=False, name=None)
        )
    # One single line on purpose: blank lines/indentation would break
    # Streamlit's markdown HTML rendering.
    st.markdown(
        f'<div class="table-wrap"><table class="record-table">'
        f'<thead><tr>{header}</tr></thead><tbody>{body}</tbody></table></div>',
        unsafe_allow_html=True
    )


def style_figure(fig, height=440, legend=None):
    """Apply the shared readable chart styling (fonts, margins, hover, axes)."""
    fig.update_layout(
        height=height,
        paper_bgcolor="white", plot_bgcolor="white",
        font=dict(family=BODY_FONT, size=15, color=DARK_PLUM),
        title=dict(
            font=dict(family=HEADING_FONT, size=18, color=PRIMARY),
            x=0.02, xanchor="left"
        ),
        margin=dict(l=65, r=30, t=70, b=70),
        hoverlabel=dict(
            font=dict(family=BODY_FONT, size=14, color=DARK_PLUM),
            bgcolor="white", bordercolor=LAVENDER
        ),
    )
    axis_style = dict(
        tickfont=dict(size=14, color=DARK_PLUM),
        title_font=dict(size=15, color=DARK_PLUM),
        gridcolor="#F1E8EE", linecolor="#D9C6E2", zerolinecolor="#E3D3EC",
        automargin=True
    )
    fig.update_xaxes(**axis_style)
    fig.update_yaxes(**axis_style)
    if legend is not None:
        base_legend = dict(
            font=dict(family=BODY_FONT, size=15, color=DARK_PLUM),
            bgcolor="rgba(255,255,255,0)", itemsizing="constant"
        )
        base_legend.update(legend)
        fig.update_layout(showlegend=True, legend=base_legend)
    return fig


# Read the latest saved data whenever Streamlit reruns the application.
df = load_data()

# ---------------------------------------------------------
# 3. SIDEBAR NAVIGATION
# ---------------------------------------------------------
st.sidebar.title("🎓 Student Analytics")
st.sidebar.caption("Student Record Management System")
st.sidebar.divider()
page = st.sidebar.radio(
    "Navigate to",
    ["Add Student Record", "View & Manage Records", "Performance Analytics"]
)
st.sidebar.divider()
st.sidebar.caption("Lavender & Rose Edition")

# ---------------------------------------------------------
# 4. ADD STUDENT RECORD
# ---------------------------------------------------------
if page == "Add Student Record":
    page_eyebrow("Data Entry")
    st.title("Add Student Record")
    st.markdown(
        "Enter the student's information below. The record will be saved "
        "after you submit the form."
    )
    show_flash()

    # The form is cleared only after a *successful* save, by changing the
    # widget keys. (Entered values are kept when validation fails.)
    form_version = st.session_state.setdefault("add_form_version", 0)

    with st.form("student_entry_form", clear_on_submit=False):
        with section_container("personal_section"):
            st.subheader("Personal and Academic Details")
            col1, col2 = st.columns(2)

            with col1:
                student_id = st.text_input(
                    "Student ID / Roll Number", placeholder="Example: MCA2026001",
                    key=f"add_id_{form_version}"
                )
                student_name = st.text_input(
                    "Student Name", placeholder="Enter full name",
                    key=f"add_name_{form_version}"
                )
                course = st.selectbox(
                    "Course / Department",
                    ["BCA", "B.Sc. Computer Science", "B.Tech", "MCA",
                     "M.Sc. Computer Science", "Other"],
                    key=f"add_course_{form_version}"
                )

            with col2:
                semester = st.selectbox(
                    "Semester", [1, 2, 3, 4, 5, 6, 7, 8],
                    key=f"add_semester_{form_version}"
                )
                attendance = st.slider(
                    "Attendance (%)", min_value=0, max_value=100, value=75,
                    key=f"add_attendance_{form_version}"
                )

        with section_container("subject_section"):
            st.subheader("Subject Marks")
            st.caption("Enter marks out of 100 for each subject (0 to 100).")
            mark1, mark2, mark3 = st.columns(3)

            # Marks start empty (value=None): an empty field is never read as 0.
            with mark1:
                python_marks = marks_input("Python Marks", f"add_python_{form_version}")
            with mark2:
                dbms_marks = marks_input("DBMS Marks", f"add_dbms_{form_version}")
            with mark3:
                statistics_marks = marks_input(
                    "Statistics Marks", f"add_statistics_{form_version}"
                )

        submitted = st.form_submit_button(
            "Add Student Record", use_container_width=True
        )

        if submitted:
            if not student_id.strip() or not student_name.strip():
                st.error("Please enter both Student ID and Student Name.")
            elif df["Student ID"].str.casefold().eq(
                student_id.strip().casefold()
            ).any():
                st.error("This Student ID already exists. Please use a unique ID.")
            elif any(
                mark is None
                for mark in (python_marks, dbms_marks, statistics_marks)
            ):
                # Nothing is calculated until all three marks are entered.
                st.error(
                    "Please enter marks for all three subjects "
                    "(Python, DBMS and Statistics) before submitting."
                )
            else:
                new_record = prepare_record(
                    student_id, student_name, course, semester, attendance,
                    int(python_marks), int(dbms_marks), int(statistics_marks)
                )
                updated_df = pd.concat(
                    [df, pd.DataFrame([new_record])], ignore_index=True
                )
                save_data(updated_df)
                st.session_state["add_form_version"] += 1   # clears the form
                flash(f"Record for {student_name.strip()} added successfully!")
                st.rerun()

    st.divider()
    with section_container("summary_banner"):
        st.subheader("Current Record Summary")
        if not df.empty:
            st.metric("Total Students Registered", len(df))
    if df.empty:
        st.info("No student records have been added yet.")
    else:
        render_table(df)

# ---------------------------------------------------------
# 5. VIEW AND MANAGE STUDENT RECORDS
# ---------------------------------------------------------
elif page == "View & Manage Records":
    page_eyebrow("Records")
    st.title("View & Manage Records")
    st.markdown("Search, review, edit or delete student records.")
    show_flash()

    if df.empty:
        st.info(
            "There are no student records available. Go to **Add Student Record** "
            "to enter the first record."
        )
    else:
        st.subheader("All Student Records")
        search_text = st.text_input(
            "Search by Student ID or Name", placeholder="Enter an ID or name"
        )

        if search_text.strip():
            filtered_df = df[
                df["Student ID"].str.contains(search_text, case=False, na=False)
                | df["Student Name"].str.contains(search_text, case=False, na=False)
            ]
        else:
            filtered_df = df

        render_table(filtered_df)
        st.caption(f"Records displayed: {len(filtered_df)}")
        st.download_button(
            "Download Records as CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="student_records.csv",
            mime="text/csv"
        )

        st.divider()
        st.subheader("Edit a Student Record")
        student_ids = df["Student ID"].tolist()
        selected_edit_id = st.selectbox(
            "Select Student ID to edit", student_ids, key="edit_student_selector"
        )
        selected_record = df[df["Student ID"] == selected_edit_id].iloc[0]

        with st.form("edit_student_form"):
            edit_col1, edit_col2 = st.columns(2)
            with edit_col1:
                edit_name = st.text_input(
                    "Student Name", value=selected_record["Student Name"],
                    key=f"edit_name_{selected_edit_id}"
                )
                course_options = [
                    "BCA", "B.Sc. Computer Science", "B.Tech", "MCA",
                    "M.Sc. Computer Science", "Other"
                ]
                current_course = selected_record["Course"]
                if current_course not in course_options:
                    course_options.append(current_course)
                edit_course = st.selectbox(
                    "Course / Department", course_options,
                    index=course_options.index(current_course),
                    key=f"edit_course_{selected_edit_id}"
                )
                current_semester = safe_int(selected_record["Semester"], 1)
                edit_semester = st.selectbox(
                    "Semester", [1, 2, 3, 4, 5, 6, 7, 8],
                    index=max(0, min(7, current_semester - 1)),
                    key=f"edit_semester_{selected_edit_id}"
                )

            with edit_col2:
                edit_attendance = st.slider(
                    "Attendance (%)", 0, 100,
                    safe_int(selected_record["Attendance (%)"], 0),
                    key=f"edit_attendance_{selected_edit_id}"
                )
                # Previously saved marks are shown; they can be modified freely.
                edit_python = marks_input(
                    "Python Marks", f"edit_python_{selected_edit_id}",
                    value=safe_int(selected_record["Python Marks"])
                )
                edit_dbms = marks_input(
                    "DBMS Marks", f"edit_dbms_{selected_edit_id}",
                    value=safe_int(selected_record["DBMS Marks"])
                )
                edit_statistics = marks_input(
                    "Statistics Marks", f"edit_statistics_{selected_edit_id}",
                    value=safe_int(selected_record["Statistics Marks"])
                )

            update_button = st.form_submit_button(
                "Update Student Record", use_container_width=True
            )

            if update_button:
                if not edit_name.strip():
                    st.error("Student Name cannot be empty.")
                elif any(
                    mark is None
                    for mark in (edit_python, edit_dbms, edit_statistics)
                ):
                    st.error(
                        "Please enter marks for all three subjects "
                        "(Python, DBMS and Statistics) before updating."
                    )
                else:
                    updated_record = prepare_record(
                        selected_edit_id, edit_name, edit_course, edit_semester,
                        edit_attendance, int(edit_python), int(edit_dbms),
                        int(edit_statistics)
                    )
                    row_index = df.index[
                        df["Student ID"] == selected_edit_id
                    ][0]
                    for column, value in updated_record.items():
                        df.loc[row_index, column] = value
                    save_data(df)
                    flash("Student record updated successfully!")
                    st.rerun()

        st.divider()
        st.subheader("Delete a Student Record")
        selected_delete_id = st.selectbox(
            "Select Student ID to delete", df["Student ID"].tolist(),
            key="delete_student_selector"
        )
        confirm_delete = st.checkbox(
            "I confirm that I want to delete this record."
        )

        if st.button("Delete Selected Record", type="secondary"):
            if confirm_delete:
                updated_df = df[
                    df["Student ID"] != selected_delete_id
                ].reset_index(drop=True)
                save_data(updated_df)
                flash("Student record deleted successfully!")
                st.rerun()
            else:
                st.warning("Please tick the confirmation checkbox first.")

# ---------------------------------------------------------
# 6. PERFORMANCE ANALYTICS
# ---------------------------------------------------------
elif page == "Performance Analytics":
    page_eyebrow("Insights")
    st.title("Performance Analytics")
    st.markdown(
        "Explore student performance through statistics and interactive charts. "
        "All visualizations are generated from the records entered in this app."
    )

    if df.empty:
        st.info("Analytics will appear here after student records have been added.")
    else:
        st.subheader("Filter Records")
        filter_col1, filter_col2 = st.columns(2)
        with filter_col1:
            course_filter = st.selectbox(
                "Select Course",
                ["All Courses"] + sorted(df["Course"].dropna().unique().tolist())
            )
        with filter_col2:
            semester_filter = st.selectbox(
                "Select Semester",
                ["All Semesters"] + sorted(
                    df["Semester"].dropna().astype(int).unique().tolist()
                )
            )

        analytics_df = df.copy()
        if course_filter != "All Courses":
            analytics_df = analytics_df[analytics_df["Course"] == course_filter]
        if semester_filter != "All Semesters":
            analytics_df = analytics_df[
                analytics_df["Semester"] == semester_filter
            ]

        if analytics_df.empty:
            st.warning("No records match the selected filters.")
        else:
            st.divider()
            st.subheader("Key Performance Indicators")
            metric1, metric2, metric3, metric4 = st.columns(4)
            metric1.metric("Total Students", len(analytics_df))
            metric2.metric(
                "Average Marks", f"{analytics_df['Average Marks'].mean():.2f}"
            )
            metric3.metric(
                "Average Attendance", f"{analytics_df['Attendance (%)'].mean():.1f}%"
            )
            metric4.metric(
                "Highest Average", f"{analytics_df['Average Marks'].max():.2f}"
            )

            st.divider()
            st.subheader("Student Performance Charts")
            chart_col1, chart_col2 = st.columns(2)

            # One colour per subject, shared by the bar and line charts.
            subject_colors = {
                "Python": LAVENDER, "DBMS": ROSE, "Statistics": PEACH
            }

            subject_average = analytics_df[SUBJECT_COLUMNS].mean().reset_index()
            subject_average.columns = ["Subject", "Average Marks"]
            subject_average["Subject"] = subject_average["Subject"].str.replace(
                " Marks", "", regex=False
            )

            # Chart 1: Subject-wise average marks (bar chart).
            with chart_col1:
                st.markdown("#### 1. Subject-wise Average Marks")
                bar_chart = px.bar(
                    subject_average, x="Subject", y="Average Marks",
                    color="Subject", color_discrete_map=subject_colors,
                    text_auto=".2f", title="Average Marks by Subject"
                )
                bar_chart.update_traces(
                    textposition="outside", cliponaxis=False,
                    textfont=dict(size=15, color=DARK_PLUM, family=BODY_FONT),
                    marker_line_color="white", marker_line_width=1.5
                )
                style_figure(bar_chart)
                bar_chart.update_layout(showlegend=False, bargap=0.35)
                bar_chart.update_xaxes(title_text="Subject")
                bar_chart.update_yaxes(
                    title_text="Average Marks", range=[0, 112],
                    tickvals=[0, 20, 40, 60, 80, 100]
                )
                st.plotly_chart(bar_chart, use_container_width=True)

            # Chart 2: Grade distribution (donut chart).
            with chart_col2:
                st.markdown("#### 2. Grade Distribution")
                counts = analytics_df["Grade"].value_counts()
                present_order = (
                    [g for g in GRADE_ORDER if g in counts.index]
                    + [g for g in counts.index if g not in GRADE_ORDER]
                )
                grade_counts = (
                    counts.reindex(present_order)
                    .rename_axis("Grade")
                    .reset_index(name="Number of Students")
                )
                grade_colors = {
                    "A+": PRIMARY, "A": LAVENDER, "B": ROSE,
                    "C": BLUSH, "D": PEACH, "F": "#C9B6D3"
                }
                # White text on the dark slices, dark text on the light ones.
                light_slices = {"C", "D", "F"}
                slice_text_colors = [
                    DARK_PLUM if g in light_slices or g not in grade_colors
                    else "white"
                    for g in grade_counts["Grade"]
                ]
                pie_chart = px.pie(
                    grade_counts, names="Grade", values="Number of Students",
                    hole=0.5, color="Grade",
                    color_discrete_map=grade_colors,
                    title="Distribution of Student Grades"
                )
                pie_chart.update_traces(
                    sort=False, textinfo="percent", textposition="auto",
                    insidetextorientation="horizontal",
                    insidetextfont=dict(
                        size=15, family=BODY_FONT, color=slice_text_colors
                    ),
                    outsidetextfont=dict(
                        size=15, family=BODY_FONT, color=DARK_PLUM
                    ),
                    marker=dict(line=dict(color="white", width=2)),
                    hovertemplate=(
                        "<b>Grade %{label}</b><br>Students: %{value}"
                        "<br>Share: %{percent}<extra></extra>"
                    )
                )
                # Legend to the right with the grade names (A+, A, B ...).
                style_figure(pie_chart, legend=dict(
                    title=dict(text="Grade", font=dict(size=15, color=DARK_PLUM)),
                    orientation="v", x=1.0, xanchor="left",
                    y=0.5, yanchor="middle", tracegroupgap=8
                ))
                pie_chart.update_layout(
                    margin=dict(l=20, r=110, t=70, b=30),
                    annotations=[dict(
                        text=f"<b>{int(grade_counts['Number of Students'].sum())}</b>"
                             "<br>Students",
                        x=0.5, y=0.5, showarrow=False,
                        font=dict(size=16, color=DARK_PLUM, family=BODY_FONT)
                    )]
                )
                st.plotly_chart(pie_chart, use_container_width=True)

            chart_col3, chart_col4 = st.columns(2)

            # Chart 3: Attendance versus average marks (scatter plot).
            with chart_col3:
                st.markdown("#### 3. Attendance vs Average Marks")
                scatter_chart = px.scatter(
                    analytics_df, x="Attendance (%)", y="Average Marks",
                    color="Course", hover_name="Student Name",
                    hover_data=["Student ID", "Grade"],
                    title="Attendance and Academic Performance",
                    color_discrete_sequence=[
                        PRIMARY, ROSE, LAVENDER, BLUSH, "#B89AC7"
                    ]
                )
                scatter_chart.update_traces(
                    marker=dict(size=13, line=dict(width=1.5, color="white"))
                )
                style_figure(scatter_chart, height=480, legend=dict(
                    title=dict(text="Course", font=dict(size=15, color=DARK_PLUM)),
                    orientation="h", x=0.5, xanchor="center",
                    y=-0.28, yanchor="top"
                ))
                scatter_chart.update_layout(margin=dict(l=65, r=30, t=70, b=120))
                scatter_chart.update_xaxes(title_text="Attendance (%)")
                scatter_chart.update_yaxes(title_text="Average Marks")
                st.plotly_chart(scatter_chart, use_container_width=True)

            # Chart 4: Distribution of average marks (histogram).
            with chart_col4:
                st.markdown("#### 4. Distribution of Average Marks")
                histogram = px.histogram(
                    analytics_df, x="Average Marks", nbins=10,
                    color_discrete_sequence=[ROSE],
                    title="Number of Students Across Marks Ranges"
                )
                histogram.update_traces(
                    marker_line_color="white", marker_line_width=1.5
                )
                style_figure(histogram, height=480)
                histogram.update_layout(bargap=0.05, showlegend=False)
                histogram.update_xaxes(title_text="Average Marks")
                histogram.update_yaxes(title_text="Number of Students")
                st.plotly_chart(histogram, use_container_width=True)

            # Chart 5: Compare the three subject marks across students (line chart).
            st.markdown("#### 5. Student-wise Subject Performance")
            long_data = analytics_df.melt(
                id_vars=["Student ID", "Student Name"],
                value_vars=SUBJECT_COLUMNS,
                var_name="Subject", value_name="Marks"
            )
            long_data["Subject"] = long_data["Subject"].str.replace(
                " Marks", "", regex=False
            )
            line_chart = px.line(
                long_data, x="Student Name", y="Marks", color="Subject",
                symbol="Subject", markers=True, hover_data=["Student ID"],
                color_discrete_map=subject_colors,
                title="Subject Marks Across Students"
            )
            line_chart.update_traces(
                line=dict(width=3), marker=dict(size=11)
            )
            style_figure(line_chart, height=500, legend=dict(
                title=dict(text="Subject", font=dict(size=15, color=DARK_PLUM)),
                orientation="v", x=1.01, xanchor="left",
                y=0.5, yanchor="middle", tracegroupgap=8
            ))
            line_chart.update_layout(margin=dict(l=65, r=30, t=70, b=110))
            line_chart.update_xaxes(title_text="Student", tickangle=-35)
            line_chart.update_yaxes(
                title_text="Marks", range=[0, 105],
                tickvals=[0, 20, 40, 60, 80, 100]
            )
            st.plotly_chart(line_chart, use_container_width=True)
            st.caption(
                "All charts and performance indicators respond to the selected "
                "course and semester filters."
            )

# ---------------------------------------------------------
# 7. FOOTER
# ---------------------------------------------------------
st.sidebar.divider()
st.sidebar.caption("Student Record & Performance Analytics System")
st.sidebar.caption("Developed using Python, Streamlit, Pandas and Plotly")