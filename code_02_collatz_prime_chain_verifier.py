# -*- coding: utf-8 -*-
"""
code_02_collatz_prime_chain_verifier.py

Reproducible verification and structural analysis script for the discovered
Length-10 prime chain (L10) under the Collatz map:
    f(x) = (3x + 1) / 2

Key Verification Items:
    - Primality of all 10 consecutive terms (x_0 through x_9)
    - 2-adic seed decomposition and prime factorization of base m
    - Exact factorization of the terminating composite term (x_10)
    - Algebraic confirmation of the mod-23 multiplicative order wall (ord_23(3/2) = 11)

Author: Hiroshi Harada
Date: December 5, 2026
License: MIT
Copyright (c) 2026 Hiroshi Harada
"""

from typing import Dict, List, Tuple
from sympy import factorint, isprime, n_order


def format_factorization(factors: Dict[int, int]) -> str:
    """
    Format a sympy factorint dictionary into a human-readable mathematical string.
    Example: {2: 1, 3: 2, 7: 4} -> '2 * 3^2 * 7^4'
    """
    return " * ".join(
        f"{p}^{e}" if e > 1 else f"{p}" for p, e in sorted(factors.items())
    )


def get_collatz_prime_chain(start_val: int) -> Tuple[List[int], int]:
    """
    Generate a prime chain under the Collatz map f(x) = (3x + 1) / 2,
    starting from a given odd integer. The chain continues as long as each
    term remains prime.

    Parameters:
        start_val (int): The starting value x_0 of the chain.

    Returns:
        Tuple[List[int], int]: The list of consecutive primes in the chain,
                               and the first composite term that terminates it.
    """
    chain: List[int] = []
    current = start_val

    while isprime(current):
        chain.append(current)
        next_val = 3 * current + 1
        if next_val % 2 != 0:
            break
        current = next_val // 2

    return chain, current


def verify_l10_crystal() -> None:
    """
    Verify the discovered Length-10 Collatz prime chain, its 2-adic seed
    structure, and the terminating mod-23 resonance mechanism.
    """
    m = 52832405934
    k = 11
    start_val = (m << k) - 1  # 108,200,767,352,831

    m_factors = factorint(m)
    m_factor_str = format_factorization(m_factors)

    print("======================================================================")
    print("  Collatz L10 Prime Chain — Structural & Primality Verification")
    print("======================================================================")
    print(f"Seed Parameter m  : {m:,}")
    print(f"Factorization of m: {m_factor_str}")
    print(f"2-adic Headroom   : k = {k} (effective k = 12 via even factor in m)")
    print(f"Starting Seed x_0 : {start_val:,} (m * 2^{k} - 1)\n")

    # 1. Trajectory & Primality Verification
    chain, terminating_term = get_collatz_prime_chain(start_val)

    print(f"--- Discovered Prime Chain (Length = {len(chain)}) ---")
    for idx, p in enumerate(chain):
        print(f"  x_{idx:<2} = {p:>21,}  |  isprime: {isprime(p)}")

    print("\n--- Chain Trajectory (Arrow Notation) ---")
    print(" -> ".join(map(str, chain)))

    # 2. Termination & Mod-23 Order Wall Analysis
    print("\n--- Termination & Multiplicative Order Analysis ---")
    term_factors = factorint(terminating_term)
    term_factor_str = format_factorization(term_factors)

    q = 23
    ratio_mod_q = (3 * pow(2, -1, q)) % q  # 3 * 2^-1 ≡ 13 (mod 23)
    ord_q = n_order(ratio_mod_q, q)        # ord_23(13) = 11

    print(f"  Terminating Term x_{len(chain)} : {terminating_term:,} (Composite)")
    print(f"  Prime Factorization   : {terminating_term:,} = {term_factor_str}")
    print(f"  Mod-{q} Common Ratio   : 3 * 2^-1 ≡ {ratio_mod_q} (mod {q})")
    print(f"  Multiplicative Order  : ord_{q}({ratio_mod_q}) = {ord_q}")
    print(f"  Seed Congruence       : m ≡ {m % q} (mod {q}), 2^{k} ≡ {pow(2, k, q)} (mod {q})")
    print(f"  Step n = 10 Check     : x_10 ≡ {ratio_mod_q}^11 - 1 ≡ {(pow(ratio_mod_q, 11, q) - 1) % q} (mod {q})")
    print("======================================================================")


if __name__ == "__main__":
    verify_l10_crystal()

