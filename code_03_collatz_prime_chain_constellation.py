# -*- coding: utf-8 -*-
"""
code_03_collatz_prime_chain_constellation.py

Polar logarithmic visualization ("Prime Constellation") for the discovered
Length-10 prime chain (L10) under the Collatz map:
    f(x) = (3x + 1) / 2

Coordinate Mapping:
    r     = ln(x_n)
    theta = 2 * pi * ln(x_n)

Because x_{n+1} / x_n ≈ 3/2, each step rotates by
    Delta_theta ≈ 2 * pi * ln(3/2) ≈ 145.97 deg,
producing a slowly precessing pentagram-like geometry (~9.84 deg per 5 steps).

Author: Hiroshi Harada
Date: December 5, 2026
License: MIT
Copyright (c) 2026 Hiroshi Harada
"""

from typing import Optional, Sequence
import numpy as np
import matplotlib.pyplot as plt


def plot_constellation(
    chaindata: Sequence[int],
    constellation_color: str = "#FFE84D",
    start_color: str = "#00E5FF",
    end_color: str = "#FF5E7E",
    title: str = "Collatz Prime Constellation\nLength-10 Prime Chain from x0 = 108,200,767,352,831",
    output_path: Optional[str] = "collatz_prime_chain_constellation_l10.png",
    dpi: int = 300,
) -> None:
    """
    Render and optionally export a high-resolution polar constellation plot
    of a Collatz prime chain.

    Parameters:
        chaindata (Sequence[int]): Ordered sequence of primes in the chain.
        constellation_color (str): Color for intermediate stars and trajectory lines.
        start_color (str): Highlight color for the starting prime x_0.
        end_color (str): Highlight color for the last confirmed prime x_{L-1}.
        title (str): Figure title.
        output_path (Optional[str]): Output PNG path (set None to skip saving).
        dpi (int): Resolution for exported image.
    """
    space_background = "#010111"
    fig = plt.figure(figsize=(10, 10), facecolor=space_background)
    ax = fig.add_subplot(111, projection="polar", facecolor=space_background)

    # --- Polar Logarithmic Mapping ---
    n_arr = np.array(chaindata, dtype=float)
    ln_n = np.log(n_arr)
    r = ln_n
    theta = 2.0 * np.pi * ln_n

    # --- Trajectory Lines ---
    ax.plot(
        theta,
        r,
        linestyle="-",
        color=constellation_color,
        linewidth=2.0,
        alpha=0.55,
        zorder=2,
        label=r"Trajectory ($x_n \to x_{n+1}$)",
    )

    # --- 3-Layer Glowing Star Renderer ---
    def draw_glow_stars(th: np.ndarray, rad: np.ndarray, color: str, label: Optional[str] = None) -> None:
        # Outer halo
        ax.scatter(th, rad, marker="*", s=420, facecolors=color, edgecolors="none", alpha=0.12, zorder=3)
        # Mid glow
        ax.scatter(th, rad, marker="*", s=180, facecolors=color, edgecolors="none", alpha=0.35, zorder=4)
        # Bright core
        ax.scatter(
            th,
            rad,
            marker="*",
            s=65,
            facecolors="white",
            edgecolors=color,
            linewidths=0.8,
            alpha=0.95,
            zorder=5,
            label=label,
        )

    last_idx = len(chaindata) - 1

    # Intermediate stars (x_1 ... x_{L-2})
    if len(chaindata) > 2:
        draw_glow_stars(
            theta[1:-1],
            r[1:-1],
            constellation_color,
            label=rf"Intermediate Primes ($x_1 \dots x_{{{last_idx - 1}}}$)",
        )

    # Highlight Start (x_0) and Last Confirmed Prime (x_{L-1})
    draw_glow_stars(theta[:1], r[:1], start_color, label=f"Start ($x_0$ = {chaindata[0]:,})")
    draw_glow_stars(
        theta[-1:],
        r[-1:],
        end_color,
        label=f"Last Prime ($x_{{{last_idx}}}$ = {chaindata[-1]:,})",
    )

    # --- Vertex Annotations (x_0 through x_{L-1}) ---
    # Offset inner (n < 5) and outer (n >= 5) labels slightly outward in opposite
    # angular directions so they remain clear of both chords and neighboring stars.
    for idx, (th, rad) in enumerate(zip(theta, r)):
        is_inner = idx < 5
        r_offset = rad + 2.0 if is_inner else rad + 2.3
        th_offset = th - 0.055 if is_inner else th + 0.035

        if idx == 0:
            txt_color, fsize, weight = start_color, 11, "bold"
        elif idx == last_idx:
            txt_color, fsize, weight = end_color, 11, "bold"
        else:
            txt_color, fsize, weight = "#E0E0F0", 9.5, "normal"

        ax.text(
            th_offset,
            r_offset,
            f"$x_{{{idx}}}$",
            color=txt_color,
            fontsize=fsize,
            fontweight=weight,
            ha="center",
            va="center",
            zorder=6,
        )

    # --- Cosmic Layout & Framing ---
    ax.set_title(title, color="white", pad=24, fontsize=16, fontweight="bold", fontname="serif")
    ax.set_ylim(0, r.max() * 1.15)
    ax.grid(True, color="#667799", linestyle=":", linewidth=0.7, alpha=0.2)
    ax.spines["polar"].set_color("#333355")
    ax.spines["polar"].set_linewidth(0.8)
    ax.set_yticklabels([])
    ax.set_xticklabels([])

    ax.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, -0.10),
        ncol=2,
        frameon=False,
        fontsize=10,
        labelcolor="white",
    )

    plt.tight_layout()
    if output_path:
        plt.savefig(output_path, dpi=dpi, facecolor=space_background, bbox_inches="tight")
        print(f"Saved high-resolution figure to: {output_path} ({dpi} dpi)")
    plt.show()


if __name__ == "__main__":
    # Discovered Length-10 Collatz Prime Chain (x_0 = 52,832,405,934 * 2^11 - 1)
    L10_CHAIN = [
        108200767352831,
        162301151029247,
        243451726543871,
        365177589815807,
        547766384723711,
        821649577085567,
        1232474365628351,
        1848711548442527,
        2773067322663791,
        4159600983995687,
    ]

    plot_constellation(L10_CHAIN)

