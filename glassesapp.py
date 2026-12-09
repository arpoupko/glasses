
import streamlit as st
import math

st.set_page_config(
    page_title="Optical Power Calculator",
    page_icon="👓",
    layout="centered"
)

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

    axis = (0.5 * math.degrees(math.atan2(j45, j0))) % 180

    return sphere, cyl, axis


# ==========================================
# FRONTEND
# ==========================================

st.title("👓 Optical Power Calculator")

st.write(
    "Convert and compare prescriptions using power vectors."
)

tab1, tab2, tab3 = st.tabs([
    "Sphero → Vectors",
    "Vectors → Sphero",
    "Compare Prescriptions"
])


# ==========================================
# TAB 1: SPHERO-CYLINDER TO VECTORS
# ==========================================

with tab1:

    st.header("Sphero-Cylinder to Power Vectors")

    st.write("Enter a prescription to calculate M, J0, and J45.")

    col1, col2, col3 = st.columns(3)

    with col1:
        sphere = st.number_input(
            "Sphere",
            value=-2.00,
            step=0.25,
            key="t1_sphere"
        )

    with col2:
        cyl = st.number_input(
            "Cylinder",
            value=-1.00,
            step=0.25,
            key="t1_cyl"
        )

    with col3:
        axis = st.number_input(
            "Axis",
            min_value=0,
            max_value=180,
            value=45,
            key="t1_axis"
        )

    if st.button("Calculate Vectors", key="tab1_button"):

        m, j0, j45 = sphero_to_vectors(sphere, cyl, axis)

        st.divider()
        st.subheader("Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("M", f"{m:.4f}")
        col2.metric("J0", f"{j0:.4f}")
        col3.metric("J45", f"{j45:.4f}")


# ==========================================
# TAB 2: VECTORS TO SPHERO-CYLINDER
# ==========================================

with tab2:

    st.header("Power Vectors to Sphero-Cylinder")

    st.write("Enter M, J0, and J45 to calculate a prescription.")

    col1, col2, col3 = st.columns(3)

    with col1:
        m = st.number_input(
            "M",
            value=-2.00,
            step=0.25,
            key="t2_m"
        )

    with col2:
        j0 = st.number_input(
            "J0",
            value=0.50,
            step=0.25,
            key="t2_j0"
        )

    with col3:
        j45 = st.number_input(
            "J45",
            value=0.50,
            step=0.25,
            key="t2_j45"
        )

    if st.button("Calculate Prescription", key="tab2_button"):

        sphere, cyl, axis = vectors_to_sphero(m, j0, j45)

        st.divider()
        st.subheader("Results")

        st.metric("Sphere", f"{sphere:+.2f} D")
        st.metric("Cylinder", f"{cyl:.2f} D")
        st.metric("Axis", f"{axis:.2f}°")


# ==========================================
# TAB 3: COMPARE TWO PRESCRIPTIONS
# ==========================================

with tab3:

    st.header("Prescription Difference")

    st.write(
        "Enter two prescriptions. The calculator converts "
        "both to vectors, subtracts them, and converts back."
    )

    st.subheader("Prescription 1")

    col1, col2, col3 = st.columns(3)

    with col1:
        sphere1 = st.number_input(
            "Sphere 1",
            value=-2.00,
            step=0.25,
            key="t3_s1"
        )

    with col2:
        cyl1 = st.number_input(
            "Cylinder 1",
            value=-1.00,
            step=0.25,
            key="t3_c1"
        )

    with col3:
        axis1 = st.number_input(
            "Axis 1",
            min_value=0,
            max_value=180,
            value=45,
            key="t3_a1"
        )

    st.subheader("Prescription 2")

    col1, col2, col3 = st.columns(3)

    with col1:
        sphere2 = st.number_input(
            "Sphere 2",
            value=-1.00,
            step=0.25,
            key="t3_s2"
        )

    with col2:
        cyl2 = st.number_input(
            "Cylinder 2",
            value=-0.50,
            step=0.25,
            key="t3_c2"
        )

    with col3:
        axis2 = st.number_input(
            "Axis 2",
            min_value=0,
            max_value=180,
            value=90,
            key="t3_a2"
        )

    if st.button("Calculate Difference", key="tab3_button"):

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

        st.divider()
        st.subheader("Intermediate Vector Differences")

        col1, col2, col3 = st.columns(3)

        col1.metric("M Difference", f"{m_diff:.4f}")
        col2.metric("J0 Difference", f"{j0_diff:.4f}")
        col3.metric("J45 Difference", f"{j45_diff:.4f}")

        # Convert back to prescription
        sphere_diff, cyl_diff, axis_diff = vectors_to_sphero(
            m_diff, j0_diff, j45_diff
        )

        st.divider()
        st.subheader("Final Prescription Difference")

        st.metric("Sphere", f"{sphere_diff:+.2f} D")
        st.metric("Cylinder", f"{cyl_diff:.2f} D")
        st.metric("Axis", f"{axis_diff:.2f}°")
