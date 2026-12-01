#!/usr/bin/env python3
"""Saturation concentrations behind the one vapour-pressure comparison the
manuscript makes (Results, DMS section; SI S3).

The manuscript reports a ratio, not an absolute challenge concentration: the
study set no concentration and measured none, so an absolute figure could not
be checked against anything. The two vapour pressures below are the only ones
the paper uses, and both are quoted at 25 C, so the ratio needs no temperature
correction. Values and molecular weights: National Research Council, Review
and Evaluation of the Army Chemical Stockpile Disposal Program, agent
properties table (GB 2.9 mm Hg at 25 C; VX 0.0007 mm Hg at 25 C).
"""
VP_MMHG_25C = {"GB": 2.9, "VX": 0.0007}
MW_G_MOL    = {"GB": 140.09, "VX": 267.37}

def c_sat(mmHg, M_g_mol, T=298.15):
    """Saturation concentration in mg/m3 from the ideal-gas law, c = PM/RT."""
    return (mmHg / 760.0) * M_g_mol * 1e6 / (0.082057 * T)

if __name__ == "__main__":
    c = {k: c_sat(VP_MMHG_25C[k], MW_G_MOL[k]) for k in VP_MMHG_25C}
    for k in ("VX", "GB"):
        print(f"c_sat({k}, 25 C) = {c[k]:.3g} mg/m3")
    print(f"GB/VX saturation ratio = {c['GB'] / c['VX']:.0f}")
