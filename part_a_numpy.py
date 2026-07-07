import numpy as np
import time

# 1. Array Creation
print("=== Array Creation ===")
a1d = np.array([10, 20, 30, 40, 50])
print("1D Array:", a1d)

a_zeros = np.zeros((3, 4))
print("Zeros:\n", a_zeros)

a_ones = np.ones((2, 3), dtype=int)
print("Ones:\n", a_ones)

a_seq = np.arange(10, 30, 3)
print("Arange:", a_seq)

a_linspace = np.linspace(0, 1, 5)
print("Linspace:", a_linspace)

a_rand = np.random.rand(3, 3)
print("Random:\n", a_rand)

# 2. Indexing, Slicing, Reshaping & Math
print("\n=== Slicing & Math ===")
mat = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])
print("Row index 1:", mat[1, :])
print("Subgrid:\n", mat[0:2, 0:2])
print("Element (2,3):", mat[2, 3])

reshaped = mat.reshape(6, 2)
print("Reshaped:\n", reshaped)
print("Flattened:", mat.reshape(-1))
print("Add 10:\n", mat + 10)
print("Square:\n", mat ** 2)

# 3. Broadcasting
print("\n=== Broadcasting ===")
m3x3 = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
row_vec = np.array([1, 2, 3])
print("Broadcast Row:\n", m3x3 + row_vec)

col_vec = np.array([[1], [10], [100]])
print("Broadcast Col:\n", m3x3 + col_vec)

# 4. Vectorization Benchmark
print("\n=== Vectorization Benchmark ===")
size = 1000000
np_arr = np.random.rand(size)
py_list = np_arr.tolist()

t0 = time.perf_counter()
loop_res = [x * 2 for x in py_list]
t_loop = time.perf_counter() - t0

t0 = time.perf_counter()
vec_res = np_arr * 2
t_vec = time.perf_counter() - t0

print(f"Loop time: {t_loop:.6f}s")
print(f"Vector time: {t_vec:.6f}s")
print(f"Speedup: {t_loop / t_vec:.2f}x")

# 5. Linear Algebra
print("\n=== Linear Algebra ===")
va = np.array([1, 2, 3])
vb = np.array([4, 5, 6])
print("Dot product:", np.dot(va, vb))

mx = np.array([[1, 2], [3, 4]])
my = np.array([[5, 6], [7, 8]])
print("Matrix product:\n", mx @ my)
print("Transpose:\n", mx.T)

inv_mat = np.array([[4, 7], [2, 6]])
inverse = np.linalg.inv(inv_mat)
print("Inverse:\n", inverse)
print("Identity Check:\n", np.round(inv_mat @ inverse, 6))
