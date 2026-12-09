
import streamlit as st
import math

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Optical Power Calculator",
    page_icon="👁️",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

    .stApp {
        background-color: #F7F8F5;
        color: #243746;
        font-family: 'DM Sans', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Playfair Display', serif !important;
        color: #193747 !important;
    }

    .main-title {
        font-family: 'Playfair Display', serif;
        font-size: 42px;
        font-weight: 600;
        color: #193747;
        margin-bottom: 4px;
    }

    .subtitle {
        color: #71817D;
        font-size: 15px;
        margin-bottom: 30px;
    }

    .section-label {
        color: #8A9B8B;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 5px;
    }

    .result-card {
        background: #FFFFFF;
        border: 1px solid #E4EAE4;
        border-radius: 14px;
        padding: 22px;
        margin: 8px 0;
    }

    .result-label {
        color: #82918A;
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 7px;
    }

    .result-value {
        color: #193747;
        font-size: 27px;
        font-weight: 600;
    }

    .result-unit {
        color: #82918A;
        font-size: 13px;
    }

    .stButton > button {
        background-color: #244B50;
        color: white;
        border-radius: 9px;
        border: none;
        padding: 10px 25px;
        font-weight: 600;
        width: 100%;
    }

    .stButton > button:hover {
        background-color: #376B68;
        color: white;
    }

    div[data-baseweb="tab-list"] {
        gap: 8px;
    }

    button[data-baseweb="tab"] {
        background-color: #EDF1EC;
        border-radius: 8px 8px 0 0;
        padding: 12px 20px;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        background-color: #244B50;
        color: white;
    }

    div[data-testid="stNumberInput"] input {
        border-radius: 8px;
    }

    hr {
        border-color: #E2E8E1;
    }

    .footer {
        color: #9AA69E;
        font-size: 12px;
        text-align: center;
        padding-top: 35px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# CALCULATION FUNCTIONS
# --------------------------------------------------

def sphero_to_vectors(sphere, cylinder, axis):
    """
    Converts sphere, cylinder, and axis into
    M, J0, and J45 power vectors.
    """

    angle = math.radians(2 * axis)

    m = sphere + cylinder / 2

    j0 = (-cylinder / 2) * math.cos(angle)
    j45 = (-cylinder / 2) * math.sin(angle)

    return m, j0, j45


def vectors_to_sphero(m, j0, j45):
    """
    Converts M, J0, and J45 into
    sphere, cylinder, and axis.
    """

    magnitude = math.sqrt(j0**2 + j45**2)

    sphere = m + magnitude
    cylinder = -2 * magnitude

    if abs(j0) < 1e-10 and abs(j45) < 1e-10:
        axis = 0.0
    else:
        axis = (0.5 * math.degrees(math.atan2(j45, j0))) % 180

    return sphere, cylinder, axis


# --------------------------------------------------
# DISPLAY HELPERS
# --------------------------------------------------

def section_header(step, title, description):
    st.markdown(f"""
        <div style="margin-top:25px; margin-bottom:15px;">
            <div class="section-label">{step}</div>
            <h3 style="margin:0;">{title}</h3>
            <div style="color:#82918A; font-size:14px;">{description}</div>
        </div>
    """, unsafe_allow_html=True)


def result_card(label, value, unit=""):
    st.markdown(f"""
        <div class="result-card">
            <div class="result-label">{label}</div>
            <div class="result-value">{value}</div>
            <div class="result-unit">{unit}</div>
        </div>
    """, unsafe_allow_html=True)


def display_vector_results(m, j0, j45):
    col1, col2, col3 = st.columns(3)

    with col1:
        result_card("M", f"{m:.2f}", "Diopters")

    with col2:
        result_card("J0", f"{j0:.2f}", "Diopters")

    with col3:
        result_card("J45", f"{j45:.2f}", "Diopters")


def display_sphero_results(sphere, cylinder, axis):
    col1, col2, col3 = st.columns(3)

    with col1:
        result_card("Sphere", f"{sphere:.2f}", "Diopters")

    with col2:
        result_card("Cylinder", f"{cylinder:.2f}", "Diopters")

    with col3:
        result_card("Axis", f"{axis:.1f}°", "Degrees")


# --------------------------------------------------
# PRESCRIPTION INPUTS
# --------------------------------------------------

def prescription_inputs(prefix, title):
    """
    The prefix is used only for unique widget keys.
    It will NOT appear in the visible field labels.
    """

    st.markdown(f"#### {title}")

    col1, col2, col3 = st.columns(3)

    with col1:
        sphere = st.number_input(
            "Sphere",
            value=0.0,
            step=0.25,
            format="%.2f",
            key=f"{prefix}_sphere"
        )

    with col2:
        cylinder = st.number_input(
            "Cylinder",
            value=0.0,
            step=0.25,
            format="%.2f",
            key=f"{prefix}_cylinder"
        )

    with col3:
        axis = st.number_input(
            "Axis",
            min_value=0,
            max_value=180,
            value=0,
            step=1,
            key=f"{prefix}_axis"
        )

    return sphere, cylinder, axis


# --------------------------------------------------
# COMBINED PRESCRIPTION RESULTS
# --------------------------------------------------

def display_combined_results(results, operation):

    m1, j01, j451 = results["vector1"]
    m2, j02, j452 = results["vector2"]

    final_m, final_j0, final_j45 = results["final_vector"]
    final_s, final_c, final_a = results["final_sphero"]

    symbol = operation

    section_header(
        "STEP 01",
        "Prescription Vectors",
        "Each prescription converted into power vectors."
    )

    st.markdown("**Prescription 1**")
    display_vector_results(m1, j01, j451)

    st.markdown("**Prescription 2**")
    display_vector_results(m2, j02, j452)

    section_header(
        "STEP 02",
        "Combined Vector",
        f"Prescription 1 {symbol} Prescription 2"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        result_card(
            "M",
            f"{m1:.2f} {symbol} {m2:.2f} = {final_m:.2f}",
            "Diopters"
        )

    with col2:
        result_card(
            "J0",
            f"{j01:.2f} {symbol} {j02:.2f} = {final_j0:.2f}",
            "Diopters"
        )

    with col3:
        result_card(
            "J45",
            f"{j451:.2f} {symbol} {j452:.2f} = {final_j45:.2f}",
            "Diopters"
        )

    section_header(
        "STEP 03",
        "Final Prescription",
        "Combined vector converted back into sphere, cylinder, and axis."
    )

    display_sphero_results(final_s, final_c, final_a)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div style="margin-bottom:30px;">
    <div class="main-title">Optical Power Calculator</div>
    <div class="subtitle">
        Precision sphero-cylindrical calculations using power vectors.
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "Sphero → Vectors",
    "Vectors → Sphero",
    "Subtract Prescriptions",
    "Add Prescriptions"
])


# ==================================================
# TAB 1: SPHERO TO VECTORS
# ==================================================

with tab1:

    section_header(
        "01 / CONVERSION",
        "Sphero-Cylinder to Power Vectors",
        "Enter a prescription to calculate M, J0, and J45."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        sphere1 = st.number_input(
            "Sphere",
            value=0.0,
            step=0.25,
            format="%.2f",
            key="t1_sphere"
        )

    with col2:
        cylinder1 = st.number_input(
            "Cylinder",
            value=0.0,
            step=0.25,
            format="%.2f",
            key="t1_cylinder"
        )

    with col3:
        axis1 = st.number_input(
            "Axis",
            min_value=0,
            max_value=180,
            value=0,
            step=1,
            key="t1_axis"
        )

    if st.button("Calculate Vectors", key="calculate_tab1"):

        m, j0, j45 = sphero_to_vectors(
            sphere1, cylinder1, axis1
        )

        st.session_state["tab1_results"] = (m, j0, j45)

    if "tab1_results" in st.session_state:

        section_header(
            "RESULT",
            "Power Vector Components",
            "Your calculated vector values."
        )

        display_vector_results(*st.session_state["tab1_results"])


# ==================================================
# TAB 2: VECTORS TO SPHERO
# ==================================================

with tab2:

    section_header(
        "02 / CONVERSION",
        "Power Vectors to Sphero-Cylinder",
        "Enter M, J0, and J45 to calculate the prescription."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        m2 = st.number_input(
            "M",
            value=0.0,
            step=0.25,
            format="%.2f",
            key="t2_m"
        )

    with col2:
        j02 = st.number_input(
            "J0",
            value=0.0,
            step=0.25,
            format="%.2f",
            key="t2_j0"
        )

    with col3:
        j452 = st.number_input(
            "J45",
            value=0.0,
            step=0.25,
            format="%.2f",
            key="t2_j45"
        )

    if st.button("Calculate Prescription", key="calculate_tab2"):

        st.session_state["tab2_results"] = vectors_to_sphero(
            m2, j02, j452
        )

    if "tab2_results" in st.session_state:

        section_header(
            "RESULT",
            "Sphero-Cylindrical Prescription",
            "Your calculated prescription in minus-cylinder notation."
        )

        display_sphero_results(*st.session_state["tab2_results"])


# ==================================================
# TAB 3: SUBTRACT PRESCRIPTIONS
# ==================================================

with tab3:

    section_header(
        "03 / COMBINATION",
        "Subtract Two Prescriptions",
        "Convert both prescriptions into vectors, then subtract their components."
    )

    prescription1 = prescription_inputs(
        "t3_p1", "Prescription 1"
    )

    st.divider()

    prescription2 = prescription_inputs(
        "t3_p2", "Prescription 2"
    )

    st.markdown("")

    if st.button("Subtract Prescriptions", key="calculate_tab3"):

        vector1 = sphero_to_vectors(*prescription1)
        vector2 = sphero_to_vectors(*prescription2)

        final_vector = tuple(
            a - b for a, b in zip(vector1, vector2)
        )

        final_sphero = vectors_to_sphero(*final_vector)

        st.session_state["tab3_results"] = {
            "vector1": vector1,
            "vector2": vector2,
            "final_vector": final_vector,
            "final_sphero": final_sphero
        }

    if "tab3_results" in st.session_state:

        display_combined_results(
            st.session_state["tab3_results"],
            "−"
        )


# ==================================================
# TAB 4: ADD PRESCRIPTIONS
# ==================================================

with tab4:

    section_header(
        "04 / COMBINATION",
        "Add Two Prescriptions",
        "Convert both prescriptions into vectors, then add their components."
    )

    prescription1 = prescription_inputs(
        "t4_p1", "Prescription 1"
    )

    st.divider()

    prescription2 = prescription_inputs(
        "t4_p2", "Prescription 2"
    )

    st.markdown("")

    if st.button("Add Prescriptions", key="calculate_tab4"):

        vector1 = sphero_to_vectors(*prescription1)
        vector2 = sphero_to_vectors(*prescription2)

        final_vector = tuple(
            a + b for a, b in zip(vector1, vector2)
        )

        final_sphero = vectors_to_sphero(*final_vector)

        st.session_state["tab4_results"] = {
            "vector1": vector1,
            "vector2": vector2,
            "final_vector": final_vector,
            "final_sphero": final_sphero
        }

    if "tab4_results" in st.session_state:

        display_combined_results(
            st.session_state["tab4_results"],
            "+"
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    OPTICAL POWER CALCULATOR · POWER VECTOR MATHEMATICS
</div>
""", unsafe_allow_html=True)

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

.stApp {
    background: #F6F7F3;
    color: #263B3A;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 1100px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    color: #203B3A !important;
    letter-spacing: -0.7px;
}

p, label {
    color: #667B77 !important;
}

/* HERO */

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

/* TABS */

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
    padding: 0 15px;
}

.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    color: #203B3A !important;
}

/* INPUTS */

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

/* BUTTONS */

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
    transform: translateY(-1px);
}

/* RESULTS */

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

/* FINAL PRESCRIPTION */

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

/* SECTION HEADERS */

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

hr {
    border-color: #E0E7DF !important;
    margin: 30px 0 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# CALCULATION FUNCTIONS
# ==========================================

def sphero_to_vectors(sphere, cyl, axis):

    a = math.radians(axis)

    # Spherical equivalent
    m = sphere + (cyl / 2)

    # Power vectors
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


def display_sphero_results(sphere, cyl, axis):

    c1, c2, c3 = st.columns(3)

    with c1:
        result_card("SPHERE", f"{sphere:+.2f}", "Diopters")

    with c2:
        result_card("CYLINDER", f"{cyl:.2f}", "Diopters")

    with c3:
        result_card("AXIS", f"{axis:.2f}°", "Degrees")


def display_vector_results(m, j0, j45):

    c1, c2, c3 = st.columns(3)

    with c1:
        result_card("M", f"{m:.4f}", "Spherical equivalent")

    with c2:
        result_card("J0", f"{j0:.4f}", "Horizontal component")

    with c3:
        result_card("J45", f"{j45:.4f}", "Oblique component")


# ==========================================
# HERO HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">
        OPTICAL CALCULATIONS / POWER VECTORS
    </div>
    <h1>Optic<span style="color:#A8C5B0;">.</span></h1>
    <p>
        A precision workspace for sphero-cylinder
        and power vector calculations.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# FOUR CALCULATOR TABS
# ==========================================

tab1, tab2, tab3, tab4 = st.tabs([
    "01 · Sphero → Vectors",
    "02 · Vectors → Sphero",
    "03 · Subtract Prescriptions",
    "04 · Add Prescriptions"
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

        if st.button(
            "Calculate Power Vectors →",
            key="tab1_button",
            use_container_width=True
        ):

            st.session_state["tab1_results"] = sphero_to_vectors(
                sphere, cyl, axis
            )

    if "tab1_results" in st.session_state:

        m, j0, j45 = st.session_state["tab1_results"]

        st.divider()

        section_header(
            "CALCULATION RESULTS",
            "Power Vector Components",
            "Your prescription expressed in M, J0, and J45."
        )

        display_vector_results(m, j0, j45)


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

        if st.button(
            "Calculate Prescription →",
            key="tab2_button",
            use_container_width=True
        ):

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

        display_sphero_results(sphere, cyl, axis)


# ==========================================
# SHARED PRESCRIPTION INPUTS FOR TABS 3 & 4
# ==========================================

def prescription_inputs(prefix):

    c1, c2, c3 = st.columns(3)

    with c1:
        sphere = st.number_input(
            f"Sphere {prefix}",
            value=-2.00,
            step=0.25,
            key=f"{prefix}_sphere"
        )

    with c2:
        cyl = st.number_input(
            f"Cylinder {prefix}",
            value=-1.00,
            step=0.25,
            key=f"{prefix}_cyl"
        )

    with c3:
        axis = st.number_input(
            f"Axis {prefix}",
            min_value=0,
            max_value=180,
            value=45,
            key=f"{prefix}_axis"
        )

    return sphere, cyl, axis


# ==========================================
# SHARED RESULTS FOR TABS 3 & 4
# ==========================================

def display_combined_results(results, operation):

    m_value, j0_value, j45_value, sphere, cyl, axis = results

    st.divider()

    section_header(
        "STEP 01 / VECTOR " + operation.upper(),
        "Intermediate Results",
        f"Prescription 1 {operation} Prescription 2."
    )

    display_vector_results(m_value, j0_value, j45_value)

    st.divider()

    section_header(
        "STEP 02 / RECONVERSION",
        "Final Prescription",
        "The resulting vector expressed as a sphero-cylinder."
    )

    display_sphero_results(sphere, cyl, axis)

    st.markdown(f"""
    <div class="final-card">
        <div class="final-label">FINAL PRESCRIPTION</div>
        <div class="final-value">
            {sphere:+.2f} &nbsp; {cyl:.2f}
            <span style="color:#648174;"> × </span>
            {axis:.2f}°
        </div>
        <div class="final-subtitle">
            Minus-cylinder notation · Prescription 1 {operation} Prescription 2
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# TAB 3: SUBTRACT PRESCRIPTIONS
# ==========================================

with tab3:

    section_header(
        "CALCULATOR 03",
        "Subtract Prescriptions",
        "Subtract two prescriptions using their power vector representations."
    )

    with st.container(border=True):

        st.markdown("**PRESCRIPTION 1**")
        sphere1, cyl1, axis1 = prescription_inputs("t3_p1")

        st.divider()

        st.markdown("**PRESCRIPTION 2**")
        sphere2, cyl2, axis2 = prescription_inputs("t3_p2")

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button(
            "Subtract Prescriptions →",
            key="tab3_button",
            use_container_width=True
        ):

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

            # Convert back to sphero-cylinder
            sphere_diff, cyl_diff, axis_diff = vectors_to_sphero(
                m_diff, j0_diff, j45_diff
            )

            st.session_state["tab3_results"] = (
                m_diff, j0_diff, j45_diff,
                sphere_diff, cyl_diff, axis_diff
            )

    if "tab3_results" in st.session_state:

        display_combined_results(
            st.session_state["tab3_results"],
            "−"
        )


# ==========================================
# TAB 4: ADD PRESCRIPTIONS
# ==========================================

with tab4:

    section_header(
        "CALCULATOR 04",
        "Add Prescriptions",
        "Combine two prescriptions using their power vector representations."
    )

    with st.container(border=True):

        st.markdown("**PRESCRIPTION 1**")
        sphere1, cyl1, axis1 = prescription_inputs("t4_p1")

        st.divider()

        st.markdown("**PRESCRIPTION 2**")
        sphere2, cyl2, axis2 = prescription_inputs("t4_p2")

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button(
            "Add Prescriptions →",
            key="tab4_button",
            use_container_width=True
        ):

            # Convert both prescriptions
            m1, j01, j451 = sphero_to_vectors(
                sphere1, cyl1, axis1
            )

            m2, j02, j452 = sphero_to_vectors(
                sphere2, cyl2, axis2
            )

            # Add vectors
            m_sum = m1 + m2
            j0_sum = j01 + j02
            j45_sum = j451 + j452

            # Convert back to sphero-cylinder
            sphere_sum, cyl_sum, axis_sum = vectors_to_sphero(
                m_sum, j0_sum, j45_sum
            )

            st.session_state["tab4_results"] = (
                m_sum, j0_sum, j45_sum,
                sphere_sum, cyl_sum, axis_sum
            )

    if "tab4_results" in st.session_state:

        display_combined_results(
            st.session_state["tab4_results"],
            "+"
        )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<br><br>
<hr>
<div style="
    text-align:center;
    color:#9BAAA1;
    font-size:11px;
    letter-spacing:2px;
">
    OPTIC · POWER VECTOR CALCULATOR
    <br><br>
    SPHERE · CYLINDER · AXIS · J0 · J45
</div>
""", unsafe_allow_html=True)
