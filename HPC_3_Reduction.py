# import random
# from multiprocessing import Pool

# if __name__ == "__main__":
#     arr = [random.randint(1, 100) for _ in range(20)]
#     chunks = [arr[i::4] for i in range(4)]

#     with Pool(4) as p:
#         total = sum(p.map(sum, chunks))
#         minimum = min(p.map(min, chunks))
#         maximum = max(p.map(max, chunks))

#     print("Array   :", arr)
#     print("Sum     :", total)
#     print("Minimum :", minimum)
#     print("Maximum :", maximum)
#     print("Average :", total / len(arr))

#*****************************2nd approch ****************
import random
from multiprocessing import Pool, cpu_count

def parallel_reduce(arr, func):
    num_workers = min(cpu_count(), len(arr))
    chunk_size = len(arr) // num_workers
    chunks = [arr[i:i + chunk_size] for i in range(0, len(arr), chunk_size)]
    with Pool(num_workers) as p:
        return p.map(func, chunks)

if __name__ == "__main__":
    n = 10
    arr = [random.randint(1, 100) for _ in range(n)]

    total_sum = sum(parallel_reduce(arr, sum))
    minimum   = min(parallel_reduce(arr, min))
    maximum   = max(parallel_reduce(arr, max))
    average   = total_sum / n

    print("Array   :", arr)
    print("Sum     :", total_sum)
    print("Minimum :", minimum)
    print("Maximum :", maximum)
    print("Average :", average)

# *****************************3nd approch ****************

# import random
# from multiprocessing import Pool, cpu_count

# def chunk_sum(data):
#     total = 0
#     for x in data:
#         total += x
#     return total

# def chunk_min(data):
#     minimum = data[0]
#     for x in data:
#         if x < minimum:
#             minimum = x
#     return minimum

# def chunk_max(data):
#     maximum = data[0]
#     for x in data:
#         if x > maximum:
#             maximum = x
#     return maximum

# def parallel_reduce(arr, func):
#     num_workers = cpu_count()
#     chunk_size = len(arr) // num_workers
#     chunks = [arr[i:i + chunk_size] for i in range(0, len(arr), chunk_size)]
#     with Pool(num_workers) as p:
#         return p.map(func, chunks)

# if __name__ == "__main__":
#     n = 10000
#     arr = [random.randint(1, 1000) for _ in range(n)]

#     total_sum = chunk_sum(parallel_reduce(arr, chunk_sum))
#     minimum   = chunk_min(parallel_reduce(arr, chunk_min))
#     maximum   = chunk_max(parallel_reduce(arr, chunk_max))
#     average   = total_sum / n

#     print("Sum     :", total_sum)
#     print("Minimum :", minimum)
#     print("Maximum :", maximum)
#     print("Average :", average)

# *****************************4nd approch ****************

# import random
# from multiprocessing import Pool, cpu_count

# if __name__ == "__main__":
#     arr = [random.randint(1, 100) for _ in range(10)]

#     num_workers = min(cpu_count(), len(arr))  # workers cant exceed array size
#     chunk_size  = len(arr) // num_workers
#     chunks      = [arr[i:i + chunk_size] for i in range(0, len(arr), chunk_size)]

#     with Pool(num_workers) as p:
#         total_sum = sum(p.map(sum, chunks))
#         minimum   = min(p.map(min, chunks))
#         maximum   = max(p.map(max, chunks))
#         average   = total_sum / len(arr)

#     print("Array   :", arr)
#     print("Sum     :", total_sum)
#     print("Minimum :", minimum)
#     print("Maximum :", maximum)
#     print("Average :", average)