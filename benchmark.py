"""
CS 3364 Project - Benchmarking & Plot Generation
Part 1: QuickHybridSort performance analysis
"""

import time
import random
import copy
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sys.setrecursionlimit(100000)

from sorting import quick_hybrid_sort, pure_quicksort, pure_insertion_sort, insertion_sort

# ─── Timing Helper ───────────────────────────────────────────────────────

def time_sort(sort_func, arr, repeats=3):
    """Time a sorting function over multiple repeats, return average seconds."""
    times = []
    for _ in range(repeats):
        a = copy.copy(arr)
        start = time.perf_counter()
        sort_func(a)
        end = time.perf_counter()
        times.append(end - start)
    return np.mean(times)


# ─── Task 2: Average run time vs K for various n (RANDOM input) ─────────

def task2_random():
    print("Task 2: Benchmarking random arrays...")
    n_values = [1000, 5000, 10000, 50000, 100000]
    K_values = list(range(1, 102, 5))  # 1, 6, 11, ..., 101

    results = {}  # n -> list of (K, time)

    for n in n_values:
        print(f"  n = {n}")
        base_arr = [random.randint(0, 10**7) for _ in range(n)]
        times_for_n = []
        for K in K_values:
            avg_t = time_sort(lambda a: quick_hybrid_sort(a, K), base_arr, repeats=3)
            times_for_n.append(avg_t)
        results[n] = times_for_n

    # Plot: Run time vs K, curves for each n
    fig, ax = plt.subplots(figsize=(10, 6))
    for n in n_values:
        ax.plot(K_values, results[n], marker='o', markersize=3, label=f'n = {n:,}')
    ax.set_xlabel('Threshold K', fontsize=12)
    ax.set_ylabel('Average Run Time (seconds)', fontsize=12)
    ax.set_title('Deliverable 1.2: QuickHybridSort – Average Run Time vs K (Random Input)', fontsize=13)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig('/home/claude/plot_task2_random.png', dpi=180)
    plt.close(fig)
    print("  -> Saved plot_task2_random.png")
    return results, K_values, n_values


# ─── Task 3: Optimal K and comparison with pure QS / IS (RANDOM) ────────

def task3_random(results_t2, K_values, n_values):
    print("Task 3: Finding optimal K and comparing algorithms (random)...")

    # Find optimal K for each n
    optimal_Ks = []
    for n in n_values:
        times = results_t2[n]
        best_idx = int(np.argmin(times))
        optimal_Ks.append(K_values[best_idx])
        print(f"  n={n:>7,}: optimal K = {K_values[best_idx]}")

    # Plot: Optimal K vs n
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(n_values, optimal_Ks, marker='s', color='tab:red', linewidth=2, markersize=8)
    ax.set_xlabel('Array Size n', fontsize=12)
    ax.set_ylabel('Optimal Threshold K', fontsize=12)
    ax.set_title('Deliverable 1.3a: Optimal K vs n (Random Input)', fontsize=13)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig('/home/claude/plot_task3_optimalK.png', dpi=180)
    plt.close(fig)

    # Comparison: Hybrid (optimal K) vs pure Quicksort vs Insertion Sort
    # Use smaller n for insertion sort since it's O(n^2)
    compare_n = [500, 1000, 2000, 5000, 10000]
    hybrid_times = []
    qs_times = []
    is_times = []

    for n in compare_n:
        print(f"  Comparing at n = {n}")
        base_arr = [random.randint(0, 10**7) for _ in range(n)]

        # Hybrid with K=20 (typical good value)
        t_h = time_sort(lambda a: quick_hybrid_sort(a, 20), base_arr, repeats=3)
        hybrid_times.append(t_h)

        # Pure Quicksort (K=1)
        t_q = time_sort(lambda a: pure_quicksort(a), base_arr, repeats=3)
        qs_times.append(t_q)

        # Pure Insertion Sort
        t_i = time_sort(lambda a: pure_insertion_sort(a), base_arr, repeats=3)
        is_times.append(t_i)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(compare_n, hybrid_times, marker='o', label='QuickHybridSort (K=20)', linewidth=2)
    ax.plot(compare_n, qs_times, marker='^', label='Pure Quicksort', linewidth=2)
    ax.plot(compare_n, is_times, marker='s', label='Pure Insertion Sort', linewidth=2)
    ax.set_xlabel('Array Size n', fontsize=12)
    ax.set_ylabel('Average Run Time (seconds)', fontsize=12)
    ax.set_title('Deliverable 1.3b: Algorithm Comparison (Random Input)', fontsize=13)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.set_yscale('log')
    fig.tight_layout()
    fig.savefig('/home/claude/plot_task3_comparison.png', dpi=180)
    plt.close(fig)
    print("  -> Saved plot_task3_optimalK.png, plot_task3_comparison.png")
    return optimal_Ks


# ─── Task 4: Repeat Tasks 2 & 3 with PRE-SORTED input ───────────────────

def task4_sorted():
    print("Task 4: Benchmarking pre-sorted arrays...")
    n_values = [1000, 5000, 10000, 50000, 100000]
    K_values = list(range(1, 102, 5))

    results = {}
    for n in n_values:
        print(f"  n = {n}")
        base_arr = list(range(n))  # already sorted
        times_for_n = []
        for K in K_values:
            avg_t = time_sort(lambda a: quick_hybrid_sort(a, K), base_arr, repeats=3)
            times_for_n.append(avg_t)
        results[n] = times_for_n

    # Plot: Run time vs K (sorted input)
    fig, ax = plt.subplots(figsize=(10, 6))
    for n in n_values:
        ax.plot(K_values, results[n], marker='o', markersize=3, label=f'n = {n:,}')
    ax.set_xlabel('Threshold K', fontsize=12)
    ax.set_ylabel('Average Run Time (seconds)', fontsize=12)
    ax.set_title('Deliverable 1.4a: QuickHybridSort – Run Time vs K (Pre-Sorted Input)', fontsize=13)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig('/home/claude/plot_task4_sorted.png', dpi=180)
    plt.close(fig)

    # Find optimal K (sorted)
    optimal_Ks_sorted = []
    for n in n_values:
        times = results[n]
        best_idx = int(np.argmin(times))
        optimal_Ks_sorted.append(K_values[best_idx])
        print(f"  n={n:>7,}: optimal K (sorted) = {K_values[best_idx]}")

    # Plot: Optimal K vs n (sorted)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(n_values, optimal_Ks_sorted, marker='s', color='tab:orange', linewidth=2, markersize=8)
    ax.set_xlabel('Array Size n', fontsize=12)
    ax.set_ylabel('Optimal Threshold K', fontsize=12)
    ax.set_title('Deliverable 1.4b: Optimal K vs n (Pre-Sorted Input)', fontsize=13)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig('/home/claude/plot_task4_optimalK_sorted.png', dpi=180)
    plt.close(fig)

    # Comparison for sorted input
    compare_n = [500, 1000, 2000, 5000, 10000]
    hybrid_times = []
    qs_times = []
    is_times = []

    for n in compare_n:
        print(f"  Comparing at n = {n} (sorted)")
        base_arr = list(range(n))

        t_h = time_sort(lambda a: quick_hybrid_sort(a, 20), base_arr, repeats=3)
        hybrid_times.append(t_h)

        t_q = time_sort(lambda a: pure_quicksort(a), base_arr, repeats=3)
        qs_times.append(t_q)

        t_i = time_sort(lambda a: pure_insertion_sort(a), base_arr, repeats=3)
        is_times.append(t_i)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(compare_n, hybrid_times, marker='o', label='QuickHybridSort (K=20)', linewidth=2)
    ax.plot(compare_n, qs_times, marker='^', label='Pure Quicksort', linewidth=2)
    ax.plot(compare_n, is_times, marker='s', label='Pure Insertion Sort', linewidth=2)
    ax.set_xlabel('Array Size n', fontsize=12)
    ax.set_ylabel('Average Run Time (seconds)', fontsize=12)
    ax.set_title('Deliverable 1.4c: Algorithm Comparison (Pre-Sorted Input)', fontsize=13)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.set_yscale('log')
    fig.tight_layout()
    fig.savefig('/home/claude/plot_task4_comparison_sorted.png', dpi=180)
    plt.close(fig)
    print("  -> Saved sorted-input plots")
    return results, optimal_Ks_sorted


# ─── Main ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    random.seed(42)
    np.random.seed(42)

    res2, Kv, nv = task2_random()
    opt_Ks = task3_random(res2, Kv, nv)
    res4, opt_Ks_sorted = task4_sorted()

    print("\nAll benchmarks and plots complete.")
