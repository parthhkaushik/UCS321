"""
Lecture: NumPy Basics
This file demonstrates core NumPy concepts step-by-step.
Each function and operation is explained using comments
for beginner-level understanding.
"""

# ======================================================
# 1. Importing NumPy
# ======================================================

# NumPy is a Python library used for numerical computing
# It provides support for arrays, matrices, and math operations
import numpy as np

# ======================================================
# 2. Array Creation
# ======================================================

print("\nARRAY CREATION")

# np.array() creates a NumPy array from a Python list
# dtype specifies the data type of elements
a = np.array([[1, 2, 3],
              [4, 5, 6]], dtype=np.float32)

print("Array a:")
print(a)

# ndim → number of dimensions of the array
print("Dimensions (ndim):", a.ndim)

# shape → returns (rows, columns)
print("Shape:", a.shape)

# dtype → data type of array elements
print("Data type:", a.dtype)

# ======================================================
# 3. Common Array Creation Functions
# ======================================================

print("\n 3 COMMON ARRAY CREATION FUNCTIONS")

# np.zeros() → creates array filled with zeros
zeros = np.zeros((2, 3))

# np.ones() → creates array filled with ones
ones = np.ones((2, 3))

# np.arange(start, stop, step) → similar to Python range()
arange_arr = np.arange(0, 10, 2)

# np.random.random(shape) → random values between 0 and 1
random_arr = np.random.random((2, 2))

print("Zeros:\n", zeros)
print("Ones:\n", ones)
print("Arange:\n", arange_arr)
print("Random:\n", random_arr)

# ======================================================
# 4. Array Danger Zone (Important Notes)
# ======================================================

print("\n 4 ARRAY DANGER ZONE")

# NumPy arrays:
# - Must be dense (no missing positions)
# - Must contain same data type
# - Must follow shape compatibility rules
print("- NumPy arrays must be dense")
print("- All elements must have same data type")
print("- Shape compatibility is required")

# ======================================================
# 5. Reshaping Arrays
# ======================================================

print("\n RESHAPING ARRAYS")

# Creating a 1D array
b = np.array([1, 2, 3, 4, 5, 6])
print("Original:", b)

# reshape(rows, columns) → changes shape without changing data
b1 = b.reshape(3, 2)
print("Reshaped (3x2):\n", b1)

# Using -1 lets NumPy automatically calculate dimension
b2 = b.reshape(2, -1)
print("Reshaped using -1:\n", b2)

# ======================================================
# 6. Transpose
# ======================================================

print("\n TRANSPOSE")

# Creating array using arange and reshape
c = np.arange(10).reshape(5, 2)
print("Original:\n", c)

# .T → transposes rows and columns
print("Transpose using .T:\n", c.T)

# ======================================================
# 7. Saving & Loading Arrays
# ======================================================

print("\n7️⃣ SAVING AND LOADING ARRAYS")

# np.savez() → saves one or more arrays in .npz file
np.savez("sample_data.npz", arr=c)

# np.load() → loads array from file
loaded = np.load("sample_data.npz")

# Access array using key name
print("Loaded array:\n", loaded["arr"])

# ======================================================
# 8. Mathematical Operations
# ======================================================

print("\n8️⃣ MATHEMATICAL OPERATIONS")

# Creating two arrays
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

# Element-wise addition
print("Addition:", x + y)

# Element-wise multiplication
print("Multiplication:", x * y)

# Element-wise division
print("Division:", y / x)

# In-place operation (modifies original array)
x = x + 10
print("In-place addition:", x)

# ======================================================
# 9. Upcasting Example
# ======================================================

print("\n9️⃣ UPCASTING")

# Image-like data stored as uint8
img = np.array([250, 251, 252], dtype=np.uint8)
print("Before:", img)

# Convert to float to avoid overflow
img_float = img.astype(np.float32)

# Adding value safely after conversion
img_float += 10
print("After conversion to float:", img_float)

# ======================================================
# 10. Universal Functions (ufuncs)
# ======================================================

print("\n🔟 UNIVERSAL FUNCTIONS")

vals = np.array([0, 1, 4, 9])

# np.sqrt() → square root
print("Square root:", np.sqrt(vals))

# np.exp() → exponential (e^x)
print("Exponential:", np.exp(vals))

# np.sin() → sine (values in radians)
print("Sine:", np.sin(vals))

# np.isnan() → checks for NaN values
print("Check NaN:", np.isnan(vals))

# ======================================================
# 11. Indexing
# ======================================================

print("\n1️⃣1️⃣ INDEXING")

# Creating a 2D array
m = np.array([[10, 20, 30],
              [40, 50, 60]])

print("Matrix:\n", m)

# Access element at row 0, column 0
print("Top-left element:", m[0, 0])

# Access entire first row
print("First row:", m[0, :])

# Access entire first column
print("First column:", m[:, 0])

# ======================================================
# 12. Python Slicing
# ======================================================

print("\n1️⃣2️⃣ SLICING")

lst = np.arange(10)
print("Original:", lst)

# First 3 elements
print("First 3:", lst[:3])

# Last 3 elements
print("Last 3:", lst[-3:])

# Step slicing
print("Step slicing:", lst[3:8:2])

# Reverse slicing
print("Reverse slicing:", lst[4:1:-1])

# ======================================================
# 13. Axes & Aggregations
# ======================================================

print("\n AXES")

mat = np.array([[1, 2, 3],
                [4, 5, 6]])

# sum() → sum of all elements
print("Sum all:", mat.sum())

# axis=0 → column-wise operation
print("Sum over rows (axis=0):", mat.sum(axis=0))

# axis=1 → row-wise operation
print("Sum over columns (axis=1):", mat.sum(axis=1))

# keepdims=True → keeps array dimension
print("Keep dims:", mat.sum(axis=1, keepdims=True))

# ======================================================
# 14. Broadcasting
# ======================================================

print("\n1️⃣4️⃣ BROADCASTING")

# Image-like array
img = np.ones((2, 2, 3))

# Color vector
color = np.array([0.1, 0.2, 0.3])

# Broadcasting automatically expands dimensions
result = img + color
print("Broadcasted result shape:", result.shape)

# ======================================================
# 15. Broadcasting Failure Example
# ======================================================

print("\n1️⃣5️⃣ BROADCASTING FAILURE")

# Broadcasting fails when shapes are incompatible
try:
    bad = img + np.array([1, 2, 3, 4])
except ValueError as e:
    print("Broadcasting Error:", e)

# ======================================================
# 16. Dot vs Element-wise Multiply
# ======================================================

print("\n1️⃣6️⃣ DOT vs MULTIPLY")

p = np.array([[1, 2],
              [3, 4]])

q = np.array([[5, 6],
              [7, 8]])

# Element-wise multiplication
print("Element-wise multiply:\n", p * q)

# np.dot() → matrix multiplication
print("Matrix multiplication (dot):\n", np.dot(p, q))

# ======================================================
# 17. End of Lecture
# ======================================================

