
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Vector Metrics Analyzer",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# SESSION STATE
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

if "vector_a" not in st.session_state:
    st.session_state.vector_a = None

if "vector_b" not in st.session_state:
    st.session_state.vector_b = None

if "results" not in st.session_state:
    st.session_state.results = None


# ==========================================
# DARK THEME - CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background-color: #171923;
    color: #E5E7EB;
}

.block-container {
    max-width: 1200px;
    padding-top: 3.5rem;
    padding-bottom: 2.5rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #202331;
    border-right: 1px solid #35394B;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #D1D5DB;
}

/* HEADINGS */

.main-title {
    color: #F3F4F6;
    font-size: 32px;
    font-weight: 750;
    margin-top: 28px;
    margin-bottom: 8px;
}

.subtitle {
    color: #9CA3AF;
    font-size: 15px;
    margin-bottom: 22px;
}

.section-title {
    color: #E5E7EB;
    font-size: 23px;
    font-weight: 700;
    margin-top: 24px;
    margin-bottom: 15px;
}

/* LOGO */

.logo-container {
    display: flex;
    align-items: center;
    gap: 12px;
}

.logo-icon {
    width: 52px;
    height: 52px;
    border-radius: 14px;
    background: linear-gradient(135deg, #514477, #8071B5);
    border: 1px solid #75679F;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #FFFFFF;
    font-size: 29px;
    font-weight: bold;
}

.logo-text {
    font-size: 19px;
    font-weight: 800;
    color: #F3F4F6;
    letter-spacing: 1px;
}

.logo-caption {
    font-size: 10px;
    color: #A5A0BD;
    letter-spacing: 1.8px;
}

/* HERO CARD */

.hero-card {
    background: linear-gradient(115deg, #29283B, #302B48);
    border: 1px solid #49425F;
    border-radius: 17px;
    padding: 30px;
    margin-top: 15px;
    margin-bottom: 28px;
}

.hero-card h2 {
    color: #F3F4F6;
    font-size: 27px;
    font-weight: 750;
}

.hero-card p {
    color: #C0BDCE;
    font-size: 15px;
    line-height: 1.8;
}

/* OPERATION CARDS */

.info-card {
    background: #222533;
    border: 1px solid #393D50;
    border-radius: 13px;
    padding: 21px;
    min-height: 155px;
    box-shadow: 0 3px 12px rgba(0, 0, 0, 0.10);
}

.info-card h3 {
    color: #B9A9EF;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 10px;
}

.info-card p {
    color: #B8BAC7;
    font-size: 14px;
    line-height: 1.6;
}

/* METRIC CARDS */

.metric-card {
    background: #222533;
    border: 1px solid #393D50;
    border-radius: 12px;
    padding: 19px;
    min-height: 112px;
    box-shadow: 0 3px 12px rgba(0, 0, 0, 0.10);
}

.metric-label {
    color: #A5A8B7;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #A99AE4;
    font-size: 23px;
    font-weight: 750;
    margin-top: 10px;
    word-break: break-word;
}

/* BUTTONS */

div.stButton > button {
    background-color: #7563A8;
    color: #FFFFFF;
    border: 1px solid #7563A8;
    border-radius: 9px;
    font-weight: 650;
    padding: 11px 18px;
    transition: 0.2s;
}

div.stButton > button:hover {
    background-color: #5D4C8B;
    color: #FFFFFF;
    border-color: #5D4C8B;
}

/* DOWNLOAD BUTTON */

div.stDownloadButton > button {
    background-color: #303044;
    color: #E5E7EB;
    border: 1px solid #55516F;
    border-radius: 9px;
    font-weight: 650;
}

div.stDownloadButton > button:hover {
    background-color: #403A5A;
    color: #FFFFFF;
}

/* INPUT FIELDS */

.stTextInput input {
    background-color: #222533;
    color: #F3F4F6;
    border: 1px solid #494D60;
    border-radius: 8px;
}

.stTextInput input:focus {
    border-color: #A99AE4;
    box-shadow: 0 0 0 1px #A99AE4;
}

.stTextInput label {
    color: #D1D5DB;
    font-weight: 600;
}

/* DIVIDERS */

hr {
    border-color: #393D50;
}

/* SIDEBAR CAPTION */

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #9295A7;
}

/* CODE BLOCK */

.stCodeBlock {
    border: 1px solid #393D50;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOGO FUNCTION
# ==========================================

def display_logo():

    st.markdown("""
    <div class="logo-container">
        <div class="logo-icon">∑</div>
        <div>
            <div class="logo-text">VECTOR</div>
            <div class="logo-caption">METRICS ANALYZER</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# CALCULATION FUNCTION
# ==========================================

def calculate_results(a, b):

    dot_product = np.dot(a, b)

    magnitude_a = np.linalg.norm(a)
    magnitude_b = np.linalg.norm(b)

    euclidean = np.linalg.norm(a - b)

    manhattan = np.sum(np.abs(a - b))

    if magnitude_a == 0 or magnitude_b == 0:
        cosine = None
    else:
        cosine = dot_product / (magnitude_a * magnitude_b)
        cosine = float(np.clip(cosine, -1.0, 1.0))

    return {
        "dot_product": float(dot_product),
        "magnitude_a": float(magnitude_a),
        "magnitude_b": float(magnitude_b),
        "euclidean": float(euclidean),
        "manhattan": float(manhattan),
        "cosine": cosine
    }


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    display_logo()

    st.write("")
    st.divider()

    st.markdown("### Navigation")

    pages = [
        "Dashboard",
        "Vector Input",
        "Calculation Results"
    ]

    selected_page = st.radio(
        "Select Page",
        pages,
        index=pages.index(st.session_state.page),
        label_visibility="collapsed"
    )

    st.session_state.page = selected_page

    st.divider()

    st.markdown("""
    <div style="
        color:#A5A8B7;
        font-size:12px;
        line-height:2;">
        <b style="color:#C6B8F0;">TECHNOLOGIES</b><br>
        Python<br>
        NumPy<br>
        Streamlit<br>
        Matplotlib
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.caption("Vector Metrics Analyzer | 2026")


# ==========================================
# PAGE 1: MAIN DASHBOARD
# ==========================================

if st.session_state.page == "Dashboard":

    display_logo()

    st.write("")
    st.write("")

    st.markdown("""
    <div class="hero-card">
        <h2>Vector Similarity & Distance Calculator</h2>
        <p>
            An interactive mathematical application developed using Python
            to calculate and analyze the similarity and distance between
            two numerical vectors.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Mathematical Operations</div>',
        unsafe_allow_html=True
    )

    # FIRST ROW

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>01. Dot Product</h3>
            <p>
                Calculates the sum of products of
                corresponding vector components.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>02. Euclidean Distance</h3>
            <p>
                Measures the straight-line distance
                between two vectors.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-card">
            <h3>03. Manhattan Distance</h3>
            <p>
                Calculates the sum of absolute differences
                between vector components.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # SECOND ROW

    col4, col5, col6 = st.columns(3)

    with col4:
        st.markdown("""
        <div class="info-card">
            <h3>04. Cosine Similarity</h3>
            <p>
                Measures the directional similarity
                between two vectors.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col5:
        st.markdown("""
        <div class="info-card">
            <h3>05. Vector Magnitude</h3>
            <p>
                Calculates the length or magnitude
                of each vector.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col6:
        st.markdown("""
        <div class="info-card">
            <h3>06. Vector Visualization</h3>
            <p>
                Graphically represents two-dimensional
                vectors for comparison.
            </p>
        </div>
        """, unsafe_allow_html=True)

   
    st.write("")
    st.divider()

    # ==========================================
    # MATHEMATICAL EQUATIONS
    # ==========================================

    st.markdown(
        '<div class="section-title">Mathematical Equations</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-card">
        <h3>01. Dot Product (Scalar Product)</h3>
        <p>Calculates the sum of products of corresponding vector components.</p>
    </div>
    """, unsafe_allow_html=True)

    st.latex(r"A \cdot B = \sum_{i=1}^{n} A_i B_i")

    st.markdown("""
    <div class="info-card">
        <h3>02. Magnitude (Vector Length)</h3>
        <p>Calculates the length or magnitude of a vector.</p>
    </div>
    """, unsafe_allow_html=True)

    st.latex(r"\|A\| = \sqrt{\sum_{i=1}^{n} A_i^2}")

    st.markdown("""
    <div class="info-card">
        <h3>03. Euclidean Distance (L2 Distance)</h3>
        <p>Measures the straight-line distance between two vectors.</p>
    </div>
    """, unsafe_allow_html=True)

    st.latex(r"d_E(A,B) = \sqrt{\sum_{i=1}^{n}(A_i-B_i)^2}")

    st.markdown("""
    <div class="info-card">
        <h3>04. Manhattan Distance (L1 Distance)</h3>
        <p>Calculates the sum of absolute differences between vector components.</p>
    </div>
    """, unsafe_allow_html=True)

    st.latex(r"d_M(A,B) = \sum_{i=1}^{n}|A_i-B_i|")

    st.markdown("""
    <div class="info-card">
        <h3>05. Cosine Similarity</h3>
        <p>Measures the directional similarity between two vectors.</p>
    </div>
    """, unsafe_allow_html=True)

    st.latex(
        r"\operatorname{Cos}(A,B) = "
        r"\frac{A \cdot B}{\|A\|\|B\|}"
    )

    st.write("")
    st.divider()

    # ==========================================
    # APPLICATION WORKFLOW
    # ==========================================

    st.markdown("### Application Workflow")

    st.markdown("""
    <div style="
        background:#222533;
        border:1px solid #393D50;
        border-radius:12px;
        padding:20px;
        text-align:center;
        color:#C3B4F0;
        font-size:15px;
        font-weight:700;">
        DASHBOARD
        <span style="color:#D69A80;"> → </span>
        VECTOR INPUT
        <span style="color:#D69A80;"> → </span>
        CALCULATION
        <span style="color:#D69A80;"> → </span>
        RESULTS
    </div>
    """, unsafe_allow_html=True)


    st.markdown("""
    <div style="
        background:#222533;
        border:1px solid #393D50;
        border-radius:12px;
        padding:20px;
        text-align:center;
        color:#C3B4F0;
        font-size:15px;
        font-weight:700;">
        DASHBOARD
        <span style="color:#D69A80;"> → </span>
        VECTOR INPUT
        <span style="color:#D69A80;"> → </span>
        CALCULATION
        <span style="color:#D69A80;"> → </span>
        RESULTS
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button("Start Analysis →", use_container_width=True):
        st.session_state.page = "Vector Input"
        st.rerun()


# ==========================================
# PAGE 2: VECTOR INPUT
# ==========================================

elif st.session_state.page == "Vector Input":

    st.markdown(
        '<div class="main-title">Vector Input</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Enter the numerical values of two vectors to begin the analysis.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Enter Vector Values")

    st.info(
        "Enter numerical values separated by commas. "
        "Both vectors must have the same number of elements."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Vector A")

        vector_a_input = st.text_input(
            "Enter Vector A values",
            value="2, 3",
            key="input_a",
            placeholder="Example: 2, 3, 4"
        )

    with col2:

        st.markdown("#### Vector B")

        vector_b_input = st.text_input(
            "Enter Vector B values",
            value="4, 5",
            key="input_b",
            placeholder="Example: 4, 5, 6"
        )

    st.write("")

    st.markdown("#### Example Input")

    st.code(
        "Vector A = 2, 3\nVector B = 4, 5",
        language="text"
    )

    st.write("")

    if st.button("Calculate Results →", use_container_width=True):

        try:

            a = np.array(
                [float(x.strip()) for x in vector_a_input.split(",")],
                dtype=float
            )

            b = np.array(
                [float(x.strip()) for x in vector_b_input.split(",")],
                dtype=float
            )

            if len(a) == 0 or len(b) == 0:

                st.error("Please enter vector values.")

            elif len(a) != len(b):

                st.error(
                    "Both vectors must contain the same number of elements."
                )

            elif not np.all(np.isfinite(a)) or not np.all(np.isfinite(b)):

                st.error(
                    "Please enter valid finite numerical values."
                )

            else:

                st.session_state.vector_a = a
                st.session_state.vector_b = b

                st.session_state.results = calculate_results(a, b)

                st.session_state.page = "Calculation Results"

                st.rerun()

        except ValueError:

            st.error(
                "Invalid input! Please enter numbers separated by commas."
            )

    st.write("")

    if st.button("← Back to Dashboard"):
        st.session_state.page = "Dashboard"
        st.rerun()


# ==========================================
# PAGE 3: CALCULATION RESULTS
# ==========================================

elif st.session_state.page == "Calculation Results":

    st.markdown(
        '<div class="main-title">Calculation Results</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Numerical analysis and graphical comparison of the entered vectors.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    if st.session_state.results is None:

        st.warning(
            "No calculation is available. Please enter the vectors first."
        )

        if st.button("Go to Vector Input"):
            st.session_state.page = "Vector Input"
            st.rerun()

    else:

        a = st.session_state.vector_a
        b = st.session_state.vector_b
        result = st.session_state.results

        # ----------------------------------
        # INPUT VECTORS
        # ----------------------------------

        st.markdown("### Input Vectors")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">VECTOR A</div>
                    <div class="metric-value">
                        {np.array2string(a)}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:

            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">VECTOR B</div>
                    <div class="metric-value">
                        {np.array2string(b)}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        # ----------------------------------
        # CALCULATION RESULTS
        # ----------------------------------

        st.markdown("### Mathematical Results")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Dot Product",
                f"{result['dot_product']:.4f}"
            )

        with col2:
            st.metric(
                "Magnitude of A",
                f"{result['magnitude_a']:.4f}"
            )

        with col3:
            st.metric(
                "Magnitude of B",
                f"{result['magnitude_b']:.4f}"
            )

        col4, col5, col6 = st.columns(3)

        with col4:
            st.metric(
                "Euclidean Distance",
                f"{result['euclidean']:.4f}"
            )

        with col5:
            st.metric(
                "Manhattan Distance",
                f"{result['manhattan']:.4f}"
            )

        with col6:

            cosine_value = (
                "Undefined"
                if result["cosine"] is None
                else f"{result['cosine']:.4f}"
            )

            st.metric(
                "Cosine Similarity",
                cosine_value
            )

        st.divider()

        # ----------------------------------
        # SIMILARITY INTERPRETATION
        # ----------------------------------

        st.markdown("### Similarity Interpretation")

        if result["cosine"] is None:

            st.warning(
                "Cosine similarity is undefined because at least "
                "one vector has zero magnitude."
            )

        else:

            st.write(
                f"Cosine Similarity: **{result['cosine']:.4f}**"
            )

            if np.isclose(result["cosine"], 1.0):

                st.success(
                    "Both vectors point in the same direction."
                )

            elif np.isclose(result["cosine"], -1.0):

                st.info(
                    "Both vectors point in opposite directions."
                )

            elif np.isclose(result["cosine"], 0.0):

                st.info(
                    "The vectors are perpendicular to each other."
                )

            else:

                st.write(
                    "The cosine similarity indicates the directional "
                    "relationship between the two vectors."
                )

        st.divider()

        # ----------------------------------
        # SMALL VECTOR VISUALIZATION
        # ----------------------------------

        st.markdown("### Vector Visualization")

        if len(a) == 2:

            # Reduced graph size: 3 x 2.4 inches

            fig, ax = plt.subplots(figsize=(3, 2.4), dpi=100)

            fig.patch.set_facecolor("#222533")
            ax.set_facecolor("#222533")

            # VECTOR A - PURPLE

            ax.quiver(
                0, 0, a[0], a[1],
                angles="xy",
                scale_units="xy",
                scale=1,
                color="#A99AE4",
                width=0.014,
                label="Vector A"
            )

            # VECTOR B - SOFT ORANGE

            ax.quiver(
                0, 0, b[0], b[1],
                angles="xy",
                scale_units="xy",
                scale=1,
                color="#E5A080",
                width=0.014,
                label="Vector B"
            )

            all_values = np.concatenate(
                [a, b, np.array([0.0])]
            )

            limit = max(
                1,
                float(np.max(np.abs(all_values))) + 1
            )

            ax.set_xlim(-limit, limit)
            ax.set_ylim(-limit, limit)

            ax.set_xlabel(
                "X-axis",
                color="#D1D5DB",
                fontsize=8
            )

            ax.set_ylabel(
                "Y-axis",
                color="#D1D5DB",
                fontsize=8
            )

            ax.set_title(
                "2D Vector Comparison",
                color="#F3F4F6",
                fontsize=9,
                fontweight="bold"
            )

            ax.axhline(
                0,
                color="#62677B",
                linewidth=0.7
            )

            ax.axvline(
                0,
                color="#62677B",
                linewidth=0.7
            )

            ax.tick_params(
                colors="#C5C7D0",
                labelsize=7
            )

            ax.grid(
                True,
                linestyle="--",
                color="#45495C",
                alpha=0.6,
                linewidth=0.5
            )

            for spine in ax.spines.values():
                spine.set_color("#45495C")

            ax.legend(
                facecolor="#303347",
                edgecolor="#55516F",
                labelcolor="white",
                fontsize=7,
                loc="upper left"
            )

            ax.set_aspect(
                "equal",
                adjustable="box"
            )

            plt.tight_layout(pad=1.0)

            # CENTER THE SMALL GRAPH

            left, center, right = st.columns([1.5, 1, 1.5])

            with center:

                st.pyplot(
                    fig,
                    use_container_width=False
                )

            plt.close(fig)

        else:

            st.info(
                "Graphical visualization is available for two-dimensional "
                "vectors. Numerical calculations support vectors of other dimensions."
            )

        st.divider()

        # ----------------------------------
        # DOWNLOAD RESULTS
        # ----------------------------------

        st.markdown("### Download Results")

        cosine_text = (
            "Undefined"
            if result["cosine"] is None
            else f"{result['cosine']:.4f}"
        )

        report = f"""
VECTOR SIMILARITY AND DISTANCE CALCULATOR
==========================================

INPUT VECTORS

Vector A: {a}
Vector B: {b}

CALCULATION RESULTS

Dot Product: {result['dot_product']:.4f}

Magnitude of Vector A: {result['magnitude_a']:.4f}

Magnitude of Vector B: {result['magnitude_b']:.4f}

Euclidean Distance: {result['euclidean']:.4f}

Manhattan Distance: {result['manhattan']:.4f}

Cosine Similarity: {cosine_text}

==========================================
Generated using Vector Metrics Analyzer
"""

        st.download_button(
            label="Download Calculation Report",
            data=report,
            file_name="vector_calculation_results.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.write("")

        # ----------------------------------
        # NAVIGATION BUTTONS
        # ----------------------------------

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "Calculate Another Pair",
                use_container_width=True
            ):

                st.session_state.page = "Vector Input"
                st.rerun()

        with col2:

            if st.button(
                "Back to Dashboard",
                use_container_width=True
            ):

                st.session_state.page = "Dashboard"
                st.rerun()
