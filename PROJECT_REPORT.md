# VECTOR SIMILARITY AND DISTANCE CALCULATOR USING PYTHON

## 1. Abstract
Vectors are important mathematical objects used in linear algebra and many computational applications. This project develops an interactive application to calculate and compare two numerical vectors. The application accepts vectors from the user and computes dot product, magnitude, Euclidean distance, Manhattan distance and cosine similarity. It uses Python for implementation, NumPy for mathematical calculations, Matplotlib for 2D visualization and Streamlit for the user interface. The project demonstrates how mathematical vector concepts can be implemented and visualized using a simple software application.

## 2. Introduction
A vector is an ordered list of numerical components. Vectors can represent points, directions or numerical features. Comparing vectors helps us understand their distance and directional similarity. This project provides a simple interface for entering two vectors and observing the results of common vector operations.

## 3. Problem Statement
Manual calculation of vector similarity and distance can become repetitive, particularly when vectors contain many components. A simple application is needed to perform these calculations accurately, quickly and in an understandable way.

## 4. Objectives
1. To understand the representation of vectors.
2. To calculate the dot product and magnitude of vectors.
3. To calculate Euclidean and Manhattan distances.
4. To calculate cosine similarity between two vectors.
5. To visualize two-dimensional vectors.
6. To demonstrate mathematical calculations using Python.

## 5. Scope
The application accepts two numerical vectors of equal dimension. It supports numerical calculations for vectors of two, three or more dimensions. It displays a graph when the input vectors are two-dimensional. The project is an educational mathematical calculator and does not train a machine-learning model.

## 6. Mathematical Background

### 6.1 Dot Product
For A = (a1, a2, ..., an) and B = (b1, b2, ..., bn):
A · B = a1b1 + a2b2 + ... + anbn.

### 6.2 Magnitude
The magnitude or length of A is:
||A|| = sqrt(a1² + a2² + ... + an²).

### 6.3 Euclidean Distance
The straight-line distance between A and B is:
dE(A,B) = sqrt((a1-b1)² + ... + (an-bn)²).

### 6.4 Manhattan Distance
The sum of the absolute component-wise differences is:
dM(A,B) = |a1-b1| + ... + |an-bn|.

### 6.5 Cosine Similarity
Cosine similarity measures the cosine of the angle between two non-zero vectors:
cos(A,B) = (A · B) / (||A|| ||B||).
For non-zero vectors, the value lies between -1 and 1. A value near 1 indicates a similar direction, 0 indicates perpendicular vectors, and -1 indicates opposite directions. It is undefined if either vector is zero.

## 7. Software and Hardware Requirements
Software:
- Python 3.9 or later
- Streamlit
- NumPy
- Matplotlib
- Visual Studio Code (recommended)

Hardware:
- A computer or laptop
- 4 GB RAM or more recommended
- Keyboard and display

## 8. System Modules
1. Input Module: accepts vector components from the user.
2. Validation Module: checks numeric input and equal vector dimensions.
3. Calculation Module: computes dot product, magnitudes, distances and cosine similarity.
4. Visualization Module: plots 2D vectors from the origin.
5. Result Module: displays and allows downloading the results.

## 9. Algorithm
1. Start the application.
2. Read vector A and vector B from the input fields.
3. Convert the comma-separated values into numerical arrays.
4. Check that all values are valid and finite.
5. Check that both vectors have the same number of components.
6. Calculate dot product.
7. Calculate the magnitude of each vector.
8. Calculate Euclidean distance.
9. Calculate Manhattan distance.
10. If both magnitudes are non-zero, calculate cosine similarity; otherwise report it as undefined.
11. If the vectors have two components, display their 2D graph.
12. Display the results and provide an option to download them.
13. Stop.

## 10. Sample Input and Output
Input:
A = (2, 3)
B = (4, 5)

Calculations:
- Dot product = (2 × 4) + (3 × 5) = 23
- Magnitude of A = sqrt(13) = 3.6056
- Magnitude of B = sqrt(41) = 6.4031
- Euclidean distance = sqrt(8) = 2.8284
- Manhattan distance = 2 + 2 = 4
- Cosine similarity = 23 / (sqrt(13) × sqrt(41)) = approximately 0.9939

## 11. Applications
- Comparing numerical feature vectors.
- Understanding similarity in information retrieval.
- Comparing document vectors in text-processing systems.
- Understanding distances in data analysis.
- Learning vector operations in linear algebra.

## 12. Advantages
- Simple and user-friendly interface.
- Performs calculations quickly.
- Reduces repetitive manual calculations.
- Supports vectors with different dimensions, provided both dimensions match.
- Provides a visual representation for 2D vectors.

## 13. Limitations
- The graph is limited to two-dimensional vectors.
- The application compares only two vectors at a time.
- The output depends on valid numerical input.
- Cosine similarity is undefined for a zero vector.

## 14. Future Enhancements
- Add 3D vector visualization.
- Compare more than two vectors.
- Add matrix operations.
- Save results in PDF or Excel format.
- Add a step-by-step explanation of each calculation.

## 15. Conclusion
The Vector Similarity and Distance Calculator demonstrates the practical implementation of important linear algebra concepts using Python. It calculates dot product, magnitude, Euclidean distance, Manhattan distance and cosine similarity. The application also visualizes two-dimensional vectors. This project helps connect mathematical theory with programming and provides a foundation for understanding vector-based methods used in data science and machine learning.

## 16. References
1. Gilbert Strang, Introduction to Linear Algebra, Wellesley-Cambridge Press.
2. NumPy documentation, https://numpy.org/doc/
3. Matplotlib documentation, https://matplotlib.org/stable/
4. Streamlit documentation, https://docs.streamlit.io/
