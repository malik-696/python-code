# #                 # task 1
# import time

# # BEFORE: Small workload
# start_before = time.time()
# total = 0
# for i in range(10000):
#     total += i
# end_before = time.time()

# # AFTER: Large workload
# start_after = time.time()
# total = 0
# for i in range(500000):
#     total += i
# end_after = time.time()

# print("Execution Time BEFORE:", end_before - start_before, "seconds")
# print("Execution Time AFTER :", end_after - start_after, "seconds")

                # task 2
                
# import time

# # --- PART 1: INCREASING INTERNAL WORKLOAD ---
# # Small workload
# start_before = time.time()
# total = 0
# for i in range(10000):
#     total += i
# end_before = time.time()

# # Large workload
# start_after = time.time()
# total = 0
# for i in range(500000):
#     total += i
# end_after = time.time()

# print("--- Internal Workload Test ---")
# print("Execution Time BEFORE:", end_before - start_before, "seconds")
# print("Execution Time AFTER :", end_after - start_after, "seconds")
# print("-" * 30)


# # --- PART 2: INCREASING FUNCTION CALLS ---
# def calculate():
#     for i in range(50000):
#         pass

# # BEFORE: Function runs once
# start_before_func = time.time()
# calculate()
# end_before_func = time.time()

# # AFTER: Function runs multiple times (10 times)
# start_after_func = time.time()
# for _ in range(10):
#     calculate()
# end_after_func = time.time()

# print("--- Function Repetition Test ---")
# print("Execution Time BEFORE:", end_before_func - start_before_func, "seconds")
# print("Execution Time AFTER :", end_after_func - start_after_func, "seconds")


                # task 3

# import time

# # --- SECTION 1: DIRECT LOOP WORKLOAD (Image 1) ---
# # Small workload
# start_before = time.time()
# total = 0
# for i in range(10000):
#     total += i
# end_before = time.time()

# # Large workload
# start_after = time.time()
# total = 0
# for i in range(500000):
#     total += i
# end_after = time.time()

# print("--- DIRECT LOOP TEST ---")
# print("Execution Time BEFORE:", end_before - start_before, "seconds")
# print("Execution Time AFTER :", end_after - start_after, "seconds")
# print("-" * 30)


# # --- SECTION 2: FUNCTION REPETITION (Image 2) ---
# def calculate():
#     for i in range(50000):
#         pass

# # Before: Run function once
# start_before_func = time.time()
# calculate()
# end_before_func = time.time()

# # After: Run function 10 times
# start_after_func = time.time()
# for _ in range(10):
#     calculate()
# end_after_func = time.time()

# print("--- FUNCTION REPETITION TEST ---")
# print("Execution Time BEFORE:", end_before_func - start_before_func, "seconds")
# print("Execution Time AFTER :", end_after_func - start_after_func, "seconds")
# print("-" * 30)


# # --- SECTION 3: DYNAMIC INPUT PARAMETER (Image 3) ---
# def process(limit):
#     for i in range(limit):
#         pass

# # Before: Small input
# start_before_proc = time.time()
# process(10000)
# end_before_proc = time.time()

# # After: Large input
# start_after_proc = time.time()
# process(300000)
# end_after_proc = time.time()

# print("--- DYNAMIC INPUT TEST ---")
# print("Execution Time BEFORE:", end_before_proc - start_before_proc, "seconds")
# print("Execution Time AFTER :", end_after_proc - start_after_proc, "seconds")

                # task 4
import time
import random

def multiply_matrices(size):
    """Creates two square matrices and multiplies them."""
    # Initialize two size x size matrices with random floats
    A = [[random.random() for _ in range(size)] for _ in range(size)]
    B = [[random.random() for _ in range(size)] for _ in range(size)]
    result = [[0 for _ in range(size)] for _ in range(size)]

    # Standard O(n^3) multiplication algorithm
    for i in range(size):
        for j in range(size):
            for k in range(size):
                result[i][j] += A[i][k] * B[k][j]
    return result

def run_test(size, runs):
    times = []
    for i in range(1, runs + 1):
        start = time.perf_counter()
        multiply_matrices(size)
        end = time.perf_counter()
        elapsed = end - start
        times.append(elapsed)
        print(f"  Run {i}: {elapsed:.4f}s")
    return sum(times) / runs

# Configuration
small_size = 50   # 50x50 matrix
large_size = 100  # 100x100 matrix
iterations = 3

print(f"--- Small Workload ({small_size}x{small_size} Matrix) ---")
avg_small = run_test(small_size, iterations)

print(f"\n--- Large Workload ({large_size}x{large_size} Matrix) ---")
avg_large = run_test(large_size, iterations)

# Results
print("\n" + "="*35)
print(f"Average Small: {avg_small:.4f}s")
print(f"Average Large: {avg_large:.4f}s")
print(f"Difference:    {avg_large - avg_small:.4f}s")
print(f"Complexity Jump: {avg_large/avg_small:.1f}x slower")