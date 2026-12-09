
    
  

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

