import random
import time

# Import your functions
from randomized_select import quickselect
from deterministic_select import select_kth


def generate_data(size, case_type):
    if case_type == "random":
        return [random.randint(1, 100000) for _ in range(size)]
    elif case_type == "sorted":
        return list(range(size))
    elif case_type == "reversed":
        return list(range(size, 0, -1))


def run_test():
    sizes = [100, 1000, 5000, 10000]
    cases = ["random", "sorted", "reversed"]

    print("\n--- Empirical Analysis ---\n")
    print(f"{'Size':<10}{'Case':<12}{'Quickselect (s)':<20}{'Deterministic (s)':<20}")

    for size in sizes:
        for case in cases:
            arr = generate_data(size, case)
            k = size // 2  # median case

            # Quickselect timing
            start = time.time()
            quickselect(arr.copy(), k)
            quick_time = time.time() - start

            # Deterministic timing
            start = time.time()
            select_kth(arr.copy(), k)
            det_time = time.time() - start

            print(f"{size:<10}{case:<12}{quick_time:<20.6f}{det_time:<20.6f}")


if __name__ == "__main__":
    run_test()