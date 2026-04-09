"""
CS 3364 - Design and Analysis of Algorithms
Project: Quick-Based Hybrid Sorting & 0/1 Knapsack

Part 1: QuickHybridSort Implementation
"""

import random
import copy


def insertion_sort(A, lo, hi):
    """Sort A[lo..hi] in-place using Insertion Sort."""
    for i in range(lo + 1, hi + 1):
        key = A[i]
        j = i - 1
        while j >= lo and A[j] > key:
            A[j + 1] = A[j]
            j -= 1
        A[j + 1] = key


def partition(A, lo, hi):
    """
    Lomuto partition scheme with median-of-three pivot selection.
    Returns the final index of the pivot.
    """
    mid = (lo + hi) // 2
    # Median-of-three: sort A[lo], A[mid], A[hi] and use median as pivot
    if A[lo] > A[mid]:
        A[lo], A[mid] = A[mid], A[lo]
    if A[lo] > A[hi]:
        A[lo], A[hi] = A[hi], A[lo]
    if A[mid] > A[hi]:
        A[mid], A[hi] = A[hi], A[mid]
    # Place pivot at hi-1 position
    A[mid], A[hi] = A[hi], A[mid]
    pivot = A[hi]

    i = lo - 1
    for j in range(lo, hi):
        if A[j] <= pivot:
            i += 1
            A[i], A[j] = A[j], A[i]
    A[i + 1], A[hi] = A[hi], A[i + 1]
    return i + 1


def quick_hybrid_sort(A, K, lo=None, hi=None):
    """
    QuickHybridSort(A, K):
      - If subarray length <= K, use Insertion Sort.
      - Otherwise, use Quicksort (with median-of-three pivot).
    Sorts A in-place.
    """
    if lo is None:
        lo = 0
    if hi is None:
        hi = len(A) - 1

    if lo < hi:
        if (hi - lo + 1) <= K:
            insertion_sort(A, lo, hi)
        else:
            p = partition(A, lo, hi)
            quick_hybrid_sort(A, K, lo, p - 1)
            quick_hybrid_sort(A, K, p + 1, hi)


def pure_quicksort(A, lo=None, hi=None):
    """Standard Quicksort (K=1 hybrid, i.e., never uses Insertion Sort)."""
    if lo is None:
        lo = 0
    if hi is None:
        hi = len(A) - 1
    if lo < hi:
        p = partition(A, lo, hi)
        pure_quicksort(A, lo, p - 1)
        pure_quicksort(A, p + 1, hi)


def pure_insertion_sort(A):
    """Standard Insertion Sort on the full array."""
    insertion_sort(A, 0, len(A) - 1)


# ─── Correctness Verification ───────────────────────────────────────────

def verify_correctness(num_tests=20):
    """Compare QuickHybridSort output against Python's built-in sorted()."""
    print("=" * 60)
    print("CORRECTNESS VERIFICATION")
    print("=" * 60)
    all_pass = True
    test_cases = []

    # Edge cases
    test_cases.append(([], "empty array"))
    test_cases.append(([1], "single element"))
    test_cases.append(([2, 1], "two elements"))
    test_cases.append(([1, 2, 3, 4, 5], "already sorted"))
    test_cases.append(([5, 4, 3, 2, 1], "reverse sorted"))
    test_cases.append(([3, 3, 3, 3], "all duplicates"))

    # Random arrays of various sizes
    for size in [10, 50, 100, 500, 1000, 5000]:
        arr = [random.randint(-10000, 10000) for _ in range(size)]
        test_cases.append((arr, f"random n={size}"))

    for K in [1, 5, 10, 20, 50, 100]:
        passed = 0
        failed = 0
        for arr, desc in test_cases:
            test_arr = copy.copy(arr)
            expected = sorted(arr)
            quick_hybrid_sort(test_arr, K)
            if test_arr == expected:
                passed += 1
            else:
                failed += 1
                all_pass = False
                print(f"  FAIL: K={K}, {desc}")
        print(f"  K={K:3d}: {passed}/{passed+failed} tests passed")

    if all_pass:
        print("\n  ALL TESTS PASSED - QuickHybridSort is correct.")
    else:
        print("\n  SOME TESTS FAILED.")
    print("=" * 60)
    return all_pass


if __name__ == "__main__":
    import sys
    sys.setrecursionlimit(50000)
    verify_correctness()
