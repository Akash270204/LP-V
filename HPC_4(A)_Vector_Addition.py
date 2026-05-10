import random, time
from multiprocessing import Pool

def add_pair(pair):
    return pair[0] + pair[1]

def manual_equal(A, B):
    for i in range(len(A)):
        if A[i] != B[i]:
            return False
    return True

if __name__ == "__main__":
    N = 10
    A = [random.randint(0, 100) for _ in range(N)]
    B = [random.randint(0, 100) for _ in range(N)]

    print("Vector A:",A)
    print("Vector B:",B)
    # Sequential
    t = time.time()
    C_seq = []
    for i in range(len(A)):
        C_seq.append(A[i] + B[i])
    print("Sequential Vector:",C_seq)
    print("Sequential Time:", time.time() - t)

    # Parallel
    t = time.time()
    with Pool() as p:
        C_par = p.map(add_pair, zip(A, B))
    print("Parallel vector:",C_par)
    print("Parallel Time  :", time.time() - t)

    print("Results Match  :", manual_equal(C_seq, C_par))