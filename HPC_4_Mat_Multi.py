import numpy as np
from numba import cuda
import time

@cuda.jit
def matmul(A, B, C):
    row, col = cuda.grid(2)
    if row < C.shape[0] and col < C.shape[1]:
        temp = 0
        for k in range(A.shape[1]):
            temp += A[row, k] * B[k, col]
        C[row, col] = temp

N = 3
A = np.random.randint(1, 10, (N, N)).astype(np.float32)
B = np.random.randint(1, 10, (N, N)).astype(np.float32)

d_A = cuda.to_device(A)
d_B = cuda.to_device(B)
d_C = cuda.device_array((N, N), dtype=np.float32)

threads = (16, 16)
blocks  = ((N + 15) // 16, (N + 15) // 16)

# GPU (Parallel)
t = time.time()
matmul[blocks, threads](d_A, d_B, d_C)
cuda.synchronize()
print("Parallel (GPU) Time:", round(time.time() - t, 4), "s")

C_gpu = d_C.copy_to_host()

# CPU (Sequential)
t = time.time()
C_seq = np.dot(A, B)
print("Sequential (CPU) Time:", round(time.time() - t, 4), "s")

print("Results Match  :", np.allclose(C_gpu, C_seq))
print("Sample C[0][0] :", C_gpu[0][0])