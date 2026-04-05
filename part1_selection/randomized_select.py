import random

def quickselect(arr, k):
    """
    Returns the k-th smallest element in the array using
    the randomized Quickselect algorithm.

    Parameters:
    arr (list): Input list
    k (int): 1-based index (k-th smallest)

    Returns:
    int: k-th smallest element
    """

    # Edge case
    if not arr:
        return None

    # Choose random pivot
    pivot = random.choice(arr)

    # Partition into three groups
    left = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # Recursive selection
    if k <= len(left):
        return quickselect(left, k)
    elif k <= len(left) + len(equal):
        return pivot
    else:
        return quickselect(right, k - len(left) - len(equal))


# Example
if __name__ == "__main__":
    arr = [7, 2, 1, 6, 8, 5, 3, 4]
    k = 3
    print("Quickselect result:", quickselect(arr, k))