# Vector Similarity and Distance Calculator

A beginner-friendly Mathematics micro project using Python, Streamlit, NumPy and Matplotlib.

## Features
- Accepts two comma-separated numerical vectors.
- Checks that the vectors contain valid numbers and have equal dimensions.
- Calculates dot product.
- Calculates magnitude (length) of each vector.
- Calculates Euclidean distance.
- Calculates Manhattan distance.
- Calculates cosine similarity (reports undefined when either vector is a zero vector).
- Plots both vectors when they are 2D.
- Allows calculation results to be downloaded as a text file.
- Supports matching vectors with 1, 2, 3, or more dimensions for numerical calculations.

## Requirements
- Python 3.9 or later recommended
- VS Code or another Python editor
- Internet connection for the first-time package installation

## Setup on Windows
1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open Terminal > New Terminal.
4. (Optional) Create a virtual environment:

   ```bash
   python -m venv venv
   ```

5. Activate it:

   ```bash
   venv\Scripts\activate
   ```

6. Install packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

7. Run the application:

   ```bash
   streamlit run app.py
   ```

8. Streamlit will show a local address in the terminal. Open it in your browser.

## Test example
Vector A: `2, 3`  
Vector B: `4, 5`

Expected results (approximately):
- Dot product: 23
- Magnitude A: 3.6056
- Magnitude B: 6.4031
- Euclidean distance: 2.8284
- Manhattan distance: 4
- Cosine similarity: 0.9923

## Mathematical formulas

Dot product:
`A · B = sum(A_i * B_i)`

Magnitude:
`||A|| = sqrt(sum(A_i^2))`

Euclidean distance:
`d(A,B) = sqrt(sum((A_i - B_i)^2))`

Manhattan distance:
`d(A,B) = sum(abs(A_i - B_i))`

Cosine similarity:
`cos(A,B) = (A · B) / (||A|| * ||B||)`

## Important note
Cosine similarity is undefined if either vector is a zero vector. The application handles this case instead of dividing by zero. Vector graphs are shown only for 2D vectors; all calculations support matching dimensions.
