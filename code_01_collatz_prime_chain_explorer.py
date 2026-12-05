# -*- coding: utf-8 -*-
"""
code_01_collatz_prime_chain_explorer.py

High-efficiency explorer for long prime chains (Generalized Cunningham Chains)
under the Collatz map:
    f(x) = (3x + 1) / 2

Key Algorithmic Features:
    - 2-adic Headroom Parameterization: x_0 = m * 2^k - 1
    - Multiplicative-Order Locks: Primitive root & subgroup coset filtering
    - Hybrid Level-3 CRT Wheel: Orthogonal synthesis of short-period primes
    - O(1) High-Prime Residue Gates: Fast boolean lookup tables up to q = 97

Author: Hiroshi Harada
Date: December 5, 2026
License: MIT
Copyright (c) 2026 Hiroshi Harada
"""

from typing import Iterator, List, Tuple
import sympy


def v2(n: int) -> int:
    """
    Compute the 2-adic valuation v_2(n).

    Returns the largest exponent b such that n = 2^b * m with m odd.
    """
    return (n & -n).bit_length() - 1


def build_level3_core_wheel(k: int = 11, target_l: int = 10) -> Tuple[int, List[int]]:
    """
    Construct the Core CRT Wheel by integrating all primes q with
    multiplicative order ord_q(3/2) <= 10: {3, 5, 7, 11, 13, 19, 29}.

    Generates a fundamental period M_core = 8,273,265 containing exactly
    19,008 permanently immune residue rails (eliminating 99.77% of the space).
    """
    core_primes = [3, 5, 7, 11, 13, 19, 29]
    m_core = 1
    valid_mod = {}

    for q in core_primes:
        m_core *= q
        bad = set()
        for n in range(target_l):
            # For q = 3 and n >= 1, x_n = m * 3^n * 2^(k-n) - 1 ≡ 2 (mod 3) is always safe
            if q == 3 and n > 0:
                continue
            coeff = (pow(3, n, q) * pow(2, k - n, q)) % q
            if coeff != 0:
                bad.add(pow(coeff, -1, q))
        valid_mod[q] = [r for r in range(q) if r not in bad]

    # Orthogonal synthesis via the Chinese Remainder Theorem (CRT)
    offsets = [0]
    curr_mod = 1
    for q in core_primes:
        next_offsets = []
        inv = pow(curr_mod, -1, q)
        for r_prev in offsets:
            for r_q in valid_mod[q]:
                t = ((r_q - r_prev) * inv) % q
                next_offsets.append(r_prev + curr_mod * t)
        offsets = next_offsets
        curr_mod *= q

    offsets.sort()
    return m_core, offsets


def level3_crt_generator(
    start_m: int,
    max_blocks: int = 100000,
    k: int = 11,
    target_l: int = 10,
) -> Iterator[int]:
    """
    Level-3 CRT Hyper-Jump Generator.

    Combines the Core CRT Wheel (M_core = 8,273,265) with Layer-2 residue gates:
      - q in {17, 23}: Completes the full Level-3 period M = 3,234,846,615 (1,870.1x compression)
      - Short-order subgroup trap primes: q = 71 (order 7), q = 97 (order 8), etc.

    Yields strictly ascending resonance seeds `m` with >12,000x effective compression.
    """
    m_core, core_offsets = build_level3_core_wheel(k, target_l)

    # Layer-2 gate primes: {17, 23} + upper primes up to 97 (including order-7 q=71 and order-8 q=97)
    gate_primes = [17, 23, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

    # Precompute O(1) boolean lookup tables for ultra-fast modular rejection
    allow_table = []
    for q in gate_primes:
        bad = set()
        for n in range(target_l):
            coeff = (pow(3, n, q) * pow(2, k - n, q)) % q
            if coeff != 0:
                bad.add(pow(coeff, -1, q))
        is_ok = tuple(r not in bad for r in range(q))
        allow_table.append((q, is_ok))

    start_blk = start_m // m_core
    print("⚙️ [Level-3 CRT Generator Ready]")
    print(f"   Core M = {m_core:,} ({len(core_offsets):,} rails) | Full Level-3 M = 3,234,846,615 (1,870.1x)")
    print(f"   Resuming scan from m >= {start_m:,} (Block {start_blk:,})...")

    for blk in range(start_blk, start_blk + max_blocks):
        base_m = blk * m_core
        for off in core_offsets:
            m = base_m + off
            if m <= start_m:
                continue

            # O(1) lookup table gate evaluation
            passed = True
            for q, is_ok in allow_table:
                if not is_ok[m % q]:
                    passed = False
                    break
            if passed:
                yield m


def run_level3_sniper(
    start_m: int = 25331646340,
    max_blocks: int = 50000,
    k: int = 11,
    target_l: int = 10,
) -> Tuple[int, int] | None:
    """
    Execute the Level-3 CRT Sniper scan.

    By default, resumes right after m = 25,331,646,340 (x_0 ≈ 5.18 * 10^13)
    to capture the Length-10 prime chain crystal at m = 52,832,405,934.
    """
    gen = level3_crt_generator(
        start_m=start_m,
        max_blocks=max_blocks,
        k=k,
        target_l=target_l,
    )

    for m in gen:
        curr = (m << k) - 1
        depth = 0
        for _ in range(target_l):
            if not sympy.isprime(curr):
                break
            depth += 1
            val = 3 * curr + 1
            b = v2(val)
            curr = val >> b

        if depth >= 8:
            a0 = (m << k) - 1
            print(f"📡 [Level-3 Resonance] Depth {depth}/{target_l} | m = {m} | x0 = {a0}")
            if depth == target_l:
                print(f"👑 [L{target_l} CRYSTAL CAPTURED!] m = {m} | x0 = {a0}")
                return m, a0

    return None


if __name__ == "__main__":
    # Ignite scan from the 51.8-trillion region (set start_m=0 to scan from the origin)
    run_level3_sniper(start_m=25331646340, max_blocks=100000)

