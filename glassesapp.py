
import streamlit as st
import math

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Optic | Power Calculator",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #F6F7F3;
    color: #263B3A;
}

/* Hide Streamlit branding */
#MainMenu, footer, header {
    visibility: hidden;
}

/* Main content */
.block-container {
    max-width: 1100px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}

/* Typography */
h1, h2, h3 {
    color: #203B3A !important;
    letter-spacing: -0.7px;
}

p, label {
    color: #667B77 !important;
}

/* Header */
.hero {
    padding: 35px 40px;
    background: #203B3A;
    border-radius: 18px;
    margin-bottom: 30px;
    color: white;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 42px;
    font-weight: 650;
    margin-bottom: 8px;
}

.hero p {
    color: #C4D5CF !important;
    font-size: 16px;
    margin-bottom: 0;
}

.eyebrow {
    color: #B6CCB9;
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: 700;
    margin-bottom: 12px;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    background: #EAEDE7;
    padding: 7px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    height: 48px;
    background: transparent;
    border-radius: 8px;
    color: #60736D;
    font-weight: 600;
    padding: 0 20px;
}

.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    color: #203B3A !important;
}

/* Input fields */
.stNumberInput input {
    background: #FFFFFF !important;
    border: 1px solid #DCE3DC !important;
    border-radius: 9px !important;
    color: #203B3A !important;
    font-size: 17px !important;
    font-weight: 600 !important;
}

.stNumberInput label {
    font-size: 13px !important;
    font-weight: 600 !important;
    color: #60736D !important;
}

/* Input cards */
.input-card {
    background: #FFFFFF;
    border: 1px solid #E2E8E1;
    border-radius: 14px;
    padding: 22px 24px 10px;
    margin: 18px 0;
}

/* Section labels */
.section-label {
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
    color: #79948A;
    margin-bottom: 5px;
}

.section-heading {
    font-size: 23px;
    font-weight: 650;
    color: #203B3A;
    margin-bottom: 5px;
}

/* Buttons */
.stButton button {
    background: #315E56 !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    height: 49px;
    font-size: 15px !important;
    font-weight: 650 !important;
    transition: 0.2s ease;
}

.stButton button:hover {
    background: #203F39 !important;
    border: none !important;
    transform: translateY(-1px);
}

/* Result cards */
.result-card {
    background: #FFFFFF;
    border: 1px solid #E0E8DF;
    border-radius: 13px;
    padding: 22px;
    text-align: center;
    min-height: 115px;
}

.result-label {
    color: #81958B;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
    margin-bottom: 12px;
}

.result-value {
    color: #203B3A;
    font-size: 28px;
    font-weight: 650;
    letter-spacing: -1px;
}

.result-unit {
    color: #8B9D95;
    font-size: 12px;
}

/* Final answer */
.final-card {
    background: #E8EFE8;
    border: 1px solid #D4E2D5;
    border-radius: 14px;
    padding: 25px;
    margin-top: 15px;
}

.final-label {
    color: #648174;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 15px;
}

.final-value {
    color: #203B3A;
    font-size: 32px;
    font-weight: 700;
}

.final-subtitle {
    color: #648174;
    font-size: 14px;
    margin-top: 8px;
}

/* Dividers */
hr {
    border-color: #E0E7DF !important;
    margin: 30px 0 !important;
}

/* Captions */
.caption {
    color: #91A29A;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# CALCULATION FUNCTIONS
# ==========================================

def sphero_to_vectors(sphere, cyl, axis):

    a = math.radians(axis)

    m = sphere + (cyl / 2)

    j0 = (-cyl / 2) * math.cos(2 * a)

    j45 = (-cyl / 2) * math.sin(2 * a)

    return m, j0, j45


def vectors_to_sphero(m, j0, j45):

    magnitude = math.sqrt(j0**2 + j45**2)

    sphere = m + magnitude

    cyl = -2 * magnitude

    if magnitude < 1e-12:
        axis = 0.0
    else:
        axis = (
            0.5 * math.degrees(math.atan2(j45, j0))
        ) % 180

    return sphere, cyl, axis


# ==========================================
# DISPLAY HELPERS
# ==========================================

def result_card(label, value, unit=""):

    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">{label}</div>
        <div class="result-value">{value}</div>
        <div class="result-unit">{unit}</div>
    </div>
    """, unsafe_allow_html=True)


def section_header(eyebrow, heading, description):

    st.markdown(f"""
    <div style="margin-top:30px; margin-bottom:22px;">
        <div class="section-label">{eyebrow}</div>
        <div class="section-heading">{heading}</div>
        <div style="color:#81948B; font-size:14px;">
            {description}
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# HERO HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">OPTICAL CALCULATIONS / POWER VECTORS</div>
    <h1>Optic<span style="color:#A8C5B0;">.</span></h1>
    <p>A precision workspace for sphero-cylinder and power vector calculations.</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# CALCULATOR TABS
# ==========================================

tab1, tab2, tab3 = st.tabs([
    "01  ·  Sphero → Vectors",
    "02  ·  Vectors → Sphero",
    "03  ·  Compare Prescriptions"
])


# ==========================================
# TAB 1: SPHERO TO VECTORS
# ==========================================

with tab1:

    section_header(
        "CALCULATOR 01",
        "Sphero-Cylinder to Vectors",
        "Convert a standard prescription into its power vector components."
    )

    with st.container(border=True):

        c1, c2, c3 = st.columns(3)

        with c1:
            sphere = st.number_input(
                "Sphere (D)",
                value=-2.00,
                step=0.25,
                key="t1_sphere"
            )

        with c2:
            cyl = st.number_input(
                "Cylinder (D)",
                value=-1.00,
                step=0.25,
                key="t1_cyl"
            )

        with c3:
            axis = st.number_input(
                "Axis (°)",
                min_value=0,
                max_value=180,
                value=45,
                key="t1_axis"
            )

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("Calculate Power Vectors  →",
                     key="tab1_button",
                     use_container_width=True):

            m, j0, j45 = sphero_to_vectors(
                sphere, cyl, axis
            )

            st.session_state["tab1_results"] = (m, j0, j45)

    if "tab1_results" in st.session_state:

        m, j0, j45 = st.session_state["tab1_results"]

        st.divider()

        section_header(
            "CALCULATION RESULTS",
            "Power Vector Components",
            "Your prescription expressed in M, J0, and J45."
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            result_card("M", f"{m:.4f}", "Spherical equivalent")

        with c2:
            result_card("J0", f"{j0:.4f}", "Horizontal component")

        with c3:
            result_card("J45", f"{j45:.4f}", "Oblique component")


# ==========================================
# TAB 2: VECTORS TO SPHERO
# ==========================================

with tab2:

    section_header(
        "CALCULATOR 02",
        "Vectors to Sphero-Cylinder",
        "Convert power vector components back into a prescription."
    )

    with st.container(border=True):

        c1, c2, c3 = st.columns(3)

        with c1:
            m = st.number_input(
                "M",
                value=-2.00,
                step=0.25,
                key="t2_m"
            )

        with c2:
            j0 = st.number_input(
                "J0",
                value=0.50,
                step=0.25,
                format="%.4f",
                key="t2_j0"
            )

        with c3:
            j45 = st.number_input(
                "J45",
                value=0.50,
                step=0.25,
                format="%.4f",
                key="t2_j45"
            )

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("Calculate Prescription  →",
                     key="tab2_button",
                     use_container_width=True):

            st.session_state["tab2_results"] = vectors_to_sphero(
                m, j0, j45
            )

    if "tab2_results" in st.session_state:

        sphere, cyl, axis = st.session_state["tab2_results"]

        st.divider()

        section_header(
            "CALCULATION RESULTS",
            "Sphero-Cylinder Prescription",
            "Your vector components converted into standard notation."
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            result_card("SPHERE", f"{sphere:+.2f}", "Diopters")

        with c2:
            result_card("CYLINDER", f"{cyl:.2f}", "Diopters")

        with c3:
            result_card("AXIS", f"{axis:.2f}°", "Degrees")

        st.markdown("""
        <div class="final-card">
            <div class="final-label">FINAL PRESCRIPTION</div>
            <div class="final-value">
                Sphere &nbsp; Cylinder × Axis
            </div>
            <div class="final-subtitle">
                Displayed in minus-cylinder notation.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# TAB 3: COMPARE PRESCRIPTIONS
# ==========================================

with tab3:

    section_header(
        "CALCULATOR 03",
        "Prescription Difference",
        "Subtract two prescriptions using their power vector representations."
    )

    with st.container(border=True):

        st.markdown("**PRESCRIPTION 1**")

        c1, c2, c3 = st.columns(3)

        with c1:
            sphere1 = st.number_input(
                "Sphere 1",
                value=-2.00,
                step=0.25,
                key="t3_s1"
            )

        with c2:
            cyl1 = st.number_input(
                "Cylinder 1",
                value=-1.00,
                step=0.25,
                key="t3_c1"
            )

        with c3:
            axis1 = st.number_input(
                "Axis 1",
                min_value=0,
                max_value=180,
                value=45,
                key="t3_a1"
            )

        st.divider()

        st.markdown("**PRESCRIPTION 2**")

        c1, c2, c3 = st.columns(3)

        with c1:
            sphere2 = st.number_input(
                "Sphere 2",
                value=-1.00,
                step=0.25,
                key="t3_s2"
            )

        with c2:
            cyl2 = st.number_input(
                "Cylinder 2",
                value=-0.50,
                step=0.25,
                key="t3_c2"
            )

        with c3:
            axis2 = st.number_input(
                "Axis 2",
                min_value=0,
                max_value=180,
                value=90,
                key="t3_a2"
            )

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("Calculate Difference  →",
                     key="tab3_button",
                     use_container_width=True):

            # Convert both prescriptions
            m1, j01, j451 = sphero_to_vectors(
                sphere1, cyl1, axis1
            )

            m2, j02, j452 = sphero_to_vectors(
                sphere2, cyl2, axis2
            )

            # Subtract vectors
            m_diff = m1 - m2
            j0_diff = j01 - j02
            j45_diff = j451 - j452

            # Convert difference back
            sphere_diff, cyl_diff, axis_diff = vectors_to_sphero(
                m_diff, j0_diff, j45_diff
            )

            st.session_state["tab3_results"] = (
                m_diff, j0_diff, j45_diff,
                sphere_diff, cyl_diff, axis_diff
            )

    if "tab3_results" in st.session_state:

        (
            m_diff, j0_diff, j45_diff,
            sphere_diff, cyl_diff, axis_diff
        ) = st.session_state["tab3_results"]

        st.divider()

        section_header(
            "STEP 01 / VECTOR SUBTRACTION",
            "Intermediate Results",
            "Prescription 1 minus Prescription 2."
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            result_card("M DIFFERENCE", f"{m_diff:.4f}")

        with c2:
            result_card("J0 DIFFERENCE", f"{j0_diff:.4f}")

        with c3:
            result_card("J45 DIFFERENCE", f"{j45_diff:.4f}")

        st.divider()

        section_header(
            "STEP 02 / RECONVERSION",
            "Final Prescription",
            "The resulting vector difference expressed as a prescription."
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            result_card("SPHERE", f"{sphere_diff:+.2f}", "Diopters")

        with c2:
            result_card("CYLINDER", f"{cyl_diff:.2f}", "Diopters")

        with c3:
            result_card("AXIS", f"{axis_diff:.2f}°", "Degrees")

        st.markdown(f"""
        <div class="final-card">
            <div class="final-label">PRESCRIPTION DIFFERENCE</div>
            <div class="final-value">
                {sphere_diff:+.2f} &nbsp; {cyl_diff:.2f}
                <span style="color:#648174;"> × </span>
                {axis_diff:.2f}°
            </div>
            <div class="final-subtitle">
                Minus-cylinder notation · Prescription 1 − Prescription 2
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<br><br>
<hr>
<div style="text-align:center; color:#9BAAA1; font-size:11px;
            letter-spacing:2px;">
    OPTIC · POWER VECTOR CALCULATOR
    <br><br>
    SPHERE · CYLINDER · AXIS · J0 · J45
</div>
""", unsafe_allow_html=True)
