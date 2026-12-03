import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Vector Similarity & Distance Calculator", page_icon="📐", layout="centered")

st.title("📐 Vector Similarity and Distance Calculator")
st.write(
    "Enter two numerical vectors with the same number of dimensions. "
    "The application calculates vector similarity, distance, dot product, and magnitude."
)

st.info("Example input: 2, 3, 4  (commas separate the vector components)")

def parse_vector(raw_text, vector_name):
    """Convert comma-separated input into a one-dimensional NumPy array."""
    try:
        parts = [part.strip() for part in raw_text.split(",")]
        if not parts or any(part == "" for part in parts):
            raise ValueError
        values = np.array([float(part) for part in parts], dtype=float)
        if not np.all(np.isfinite(values)):
            raise ValueError
        return values
    except ValueError:
        raise ValueError(
            f"{vector_name} must contain only valid finite numbers separated by commas."
        )

with st.form("vector_form"):
    col1, col2 = st.columns(2)
    with col1:
        vector_a_text = st.text_input("Vector A", value="2, 3")
    with col2:
        vector_b_text = st.text_input("Vector B", value="4, 5")
    submitted = st.form_submit_button("Calculate", type="primary", use_container_width=True)

if submitted:
    try:
        A = parse_vector(vector_a_text, "Vector A")
        B = parse_vector(vector_b_text, "Vector B")

        if A.size != B.size:
            st.error("Both vectors must have the same number of components.")
        else:
            dot_product = float(np.dot(A, B))
            magnitude_a = float(np.linalg.norm(A))
            magnitude_b = float(np.linalg.norm(B))
            euclidean_distance = float(np.linalg.norm(A - B))
            manhattan_distance = float(np.sum(np.abs(A - B)))

            if magnitude_a == 0 or magnitude_b == 0:
                cosine_similarity = None
            else:
                cosine_similarity = float(dot_product / (magnitude_a * magnitude_b))
                # Protect against tiny floating-point rounding outside [-1, 1].
                cosine_similarity = float(np.clip(cosine_similarity, -1.0, 1.0))

            st.divider()
            st.header("Calculation Results")
            st.caption(f"Vector A: {A.tolist()}  |  Vector B: {B.tolist()}  |  Dimensions: {A.size}")

            c1, c2 = st.columns(2)
            c1.metric("Dot product", f"{dot_product:.4f}")
            c2.metric("Euclidean distance", f"{euclidean_distance:.4f}")
            c3, c4 = st.columns(2)
            c3.metric("Manhattan distance", f"{manhattan_distance:.4f}")
            c4.metric("Magnitude of A", f"{magnitude_a:.4f}")
            c5, c6 = st.columns(2)
            c5.metric("Magnitude of B", f"{magnitude_b:.4f}")
            if cosine_similarity is None:
                c6.metric("Cosine similarity", "Undefined")
                st.warning(
                    "Cosine similarity is undefined when either vector is a zero vector, "
                    "because its magnitude is zero."
                )
            else:
                c6.metric("Cosine similarity", f"{cosine_similarity:.4f}")
                if np.isclose(cosine_similarity, 1.0):
                    interpretation = "Same direction (maximum positive similarity)."
                elif np.isclose(cosine_similarity, -1.0):
                    interpretation = "Opposite directions."
                elif np.isclose(cosine_similarity, 0.0):
                    interpretation = "Perpendicular vectors (zero cosine similarity)."
                elif cosine_similarity > 0:
                    interpretation = "The angle between the vectors is acute."
                else:
                    interpretation = "The angle between the vectors is obtuse."
                st.success(interpretation)

                st.subheader("Mathematical Formulas")

                st.write("1. Dot Product")
                st.latex(r"A \cdot B = \sum_{i=1}^{n} A_i B_i")

                st.write("2. Magnitude (Length of a Vector)")
                st.latex(r"\|A\| = \sqrt{\sum_{i=1}^{n} A_i^2}")

                st.write("3. Euclidean Distance")
                st.latex(r"d_E(A,B) = \sqrt{\sum_{i=1}^{n}(A_i-B_i)^2}")

                st.write("4. Manhattan Distance")
                st.latex(r"d_M(A,B) = \sum_{i=1}^{n}|A_i-B_i|")

                st.write("5. Cosine Similarity")
                st.latex(r"\operatorname{Cos}(A,B) = \frac{A \cdot B}{\|A\|\|B\|}")

            if A.size == 2:
                st.subheader("2D Vector Visualization")
                fig, ax = plt.subplots(figsize=(7, 5))
                ax.quiver(
                    0, 0, A[0], A[1], angles="xy", scale_units="xy", scale=1,
                    color="tab:blue", label="Vector A", width=0.008
                )
                ax.quiver(
                    0, 0, B[0], B[1], angles="xy", scale_units="xy", scale=1,
                    color="tab:orange", label="Vector B", width=0.008
                )
                all_values = np.concatenate((A, B, np.array([0.0, 0.0])))
                low = float(np.min(all_values)) - 1
                high = float(np.max(all_values)) + 1
                if np.isclose(low, high):
                    low, high = -1, 1
                ax.set_xlim(low, high)
                ax.set_ylim(low, high)
                ax.set_xlabel("X-axis")
                ax.set_ylabel("Y-axis")
                ax.set_title("Vectors from the origin")
                ax.axhline(0, linewidth=0.8)
                ax.axvline(0, linewidth=0.8)
                ax.grid(True, linestyle="--", alpha=0.5)
                ax.set_aspect("equal", adjustable="box")
                ax.legend()
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.info(
                    "The numerical calculations work for any matching vector dimension. "
                    "The graph is displayed only for 2D vectors."
                )

            st.download_button(
                "Download results as text",
                data=(
                    f"Vector Similarity and Distance Calculator\\n"
                    f"Vector A: {A.tolist()}\\nVector B: {B.tolist()}\\n"
                    f"Dot product: {dot_product:.6f}\\n"
                    f"Magnitude A: {magnitude_a:.6f}\\n"
                    f"Magnitude B: {magnitude_b:.6f}\\n"
                    f"Euclidean distance: {euclidean_distance:.6f}\\n"
                    f"Manhattan distance: {manhattan_distance:.6f}\\n"
                    f"Cosine similarity: "
                    f"{'Undefined' if cosine_similarity is None else f'{cosine_similarity:.6f}'}\\n"
                ),
                file_name="vector_calculation_results.txt",
                mime="text/plain",
            )

    except ValueError as error:
        st.error(str(error))

st.divider()
st.caption("Micro project in Mathematics – Linear Algebra | Built using Python, NumPy, Matplotlib and Streamlit")
