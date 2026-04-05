def select_kth(arr, k):
    """
    Returns the k-th smallest element (1-based index)
    using the Median of Medians algorithm.
    """

    # Edge case: empty array
    if not arr:
        return None

    # If only one element, return it
    if len(arr) == 1:
        return arr[0]

    # Step 1: Break array into chunks of size 5
    chunks = []
    for i in range(0, len(arr), 5):
        chunks.append(arr[i:i+5])

    # Step 2: Find median of each chunk
    medians = []
    for chunk in chunks:
        sorted_chunk = sorted(chunk)
        median = sorted_chunk[len(sorted_chunk) // 2]
        medians.append(median)

    # Step 3: Choose pivot
    if len(medians) <= 5:
        pivot = sorted(medians)[len(medians) // 2]
    else:
        pivot = select_kth(medians, len(medians) // 2 + 1)

    # Step 4: Partition around pivot
    lower = []
    equal = []
    higher = []

    for value in arr:
        if value < pivot:
            lower.append(value)
        elif value > pivot:
            higher.append(value)
        else:
            equal.append(value)

    # Step 5: Decide where k lies
    if k <= len(lower):
        return select_kth(lower, k)
    elif k <= len(lower) + len(equal):
        return pivot
    else:
        new_k = k - len(lower) - len(equal)
        return select_kth(higher, new_k)


# -----------------------------
# Example Test Case
# -----------------------------
if __name__ == "__main__":
    data = [7, 2, 1, 6, 8, 5, 3, 4]
    k = 3

    result = select_kth(data, k)
    print("Kth smallest (deterministic):", result)