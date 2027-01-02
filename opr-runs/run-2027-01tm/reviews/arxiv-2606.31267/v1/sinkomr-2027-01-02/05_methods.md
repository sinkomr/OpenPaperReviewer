# Phase 5: Methods deep-dive

## Topic 1: The continuum model and the Chern numbers (rebuilt by this review)

**What the paper does.** Eqs. (1)-(14), pp. 14-17; λI = 2.0 cos 3Φ, λR = 0.5, λKM = 0.01 meV; 0.35 of the SOC on layer 3. Fig. 2j-m gives valley Chern numbers at D = 0.5 V/nm.

**What standard practice requires.** All parameters, an isolating gap for any band given a Chern number, and convergence [C-004].

**Assessment.** Gap. (i) v3 and v4 have no values; Δ' = 50 meV does not appear in eqs. (2)-(3); the text puts the AB bilayer on top (p. 5, p. 14) while eq. (1), "the top layer of the AB bilayer to the bottom layer of the BA bilayer" and SOC on L3/L4 put BA on top. (ii) No gap or convergence is reported.

**Rebuild (review calculation, not the authors' code).** Koshino's AB-BA Hamiltonian [C-004] with u0 = 79.7, u0' = 97.5, γ1 = 400, Δ' = 50 meV, γ3 = 320, γ4 = 44 meV, θ = 0.9°, d = 1.005 nm, ε = 3, K valley, plane waves with |G| ≤ 2.6-3.5 |G1|, proximity terms of eqs. (8)-(10) on the proximitized outer layer and 0.35 of them on its neighbour. Chern numbers by the lattice link-variable method. The code is in `rebuild_model.txt`.

1. The printed band energies are not reproduced: at v_F = 1.0e6 m/s, D = 0.5 V/nm, the neutrality level is 12.5 meV (printed 16.61). A coarse scan of signs of v3, v4, Δ', D and v_F did not give an exact match.
2. Chern number of the first valence moiré band as a whole (both spin subbands), λR = 0.5 meV, magnitude (the sign is a convention). "AB side" puts WSe2 on the AB bilayer (p. 5, p. 14); "BA side" puts it on L3/L4 of the order in eq. (7) (p. 17).

| v_F (m/s), D (V/nm), side | λI = 2.0 (0°) | λI = 1.41 (15°) | λI = 0 (30°) |
|---|---|---|---|
| 1.0e6, 0.5, AB | 2 | 0 | 0 |
| 1.0e6, 0.5, BA | 2 | 2 | 0 |
| 1.0e6, 0.6, AB | 2 | 2 | 2 |
| 1.0e6, 0.6, BA | 2 | 2 | 2 |
| 0.87e6 and 0.798e6, 0.5, BA | 0 | 0 | 0 |

Without any SOC at 0.5 V/nm and 1.0e6 m/s it is 0. The first row matches the four values of Fig. 2j-m. The λI = 2.0 and 1.41 entries of the first row, and λI = 2.0 and 1.41 for the BA side at 0.5, were checked on meshes refined around Γ. In the first row the upper subband has 0 and the lower 2 at λI = 2.0, not 1 and 1.
3. Where the value changes with λI: near Γ the Ising splitting exceeds the spacing to the second moiré band (about 0.4 meV per spin), bands of opposite spin cross, and Rashba coupling opens a very small gap. The smallest gap found between the first and second moiré pairs at λI = 2.0 is 0.001 meV (AB side) and about 0.02 meV (BA side). With λR = 0 the spins decouple, and the per-spin values of the first and second bands do not change with λI (0 and 1 at 0.5 V/nm, 1 and 1 at 0.6 V/nm, both at 1.0e6 m/s; 0 and 1 at 0.87e6).

The rebuild is sensitive to: the unstated v3, v4 and matrix convention (high), v_F (high), D (high), the side carrying WSe2 (high at 15°). It would be overturned by the authors' code showing an isolating gap of appreciable size and the same integers at 0.6 V/nm.

**Claims affected.** B-04, B-07, B-08, B-09, E-04, E-05, F-02.

**What would close it.** Code, all hoppings, direct gaps and Chern numbers against Φ, λI, λR, D and v_F.

## Topic 2: Angle law and the Rashba-Ising competition

**What the paper does.** Eqs. (12)-(13).

**What standard practice requires.** Values consistent with the cited calculations [C-001, C-002, C-003].

**Assessment.** The law is a reasonable choice for WSe2 [C-003], but the conclusions drawn from it are not: λI(Φ)/λR = 4 cos 3Φ, which is 4.0 at 0°, 3.6 at 9°, 2.8 at 15° and 1 only at 25.2°.

**Claims affected.** A-01, B-05, B-06.

**What would close it.** Correct the statement of which term dominates at 15°.

## Topic 3: Alignment, fabrication and devices

**What the paper does.** Optical edge alignment; ±2° estimate (p. 13). Devices: D1 (θ 0.93°), D2 (0.80°), D3 (0.83°) shown; D4-D7 only in the supplement.

**What standard practice requires.** Independent orientation measurement when a result depends on it [C-008]; matched controls shown.

**Assessment.** Gap. Edge type is not determined, and the shown 0° and 15° devices differ in θ. θ from n_s is sound and consistent with the gridlines of Figs. 3 and 4.

**Claims affected.** F-01, F-04, F-05, F-06, F-07.

**What would close it.** SHG or Raman orientation on each stack; D2 and D5 side by side.

## Topic 4: Magnetotransport and Chern assignment

**What the paper does.** Fans of R_xx and R_xy at D = 0.6 V/nm; line cut (Fig. 4d).

**What standard practice requires.** Fan slope, R_xy and R_xx together [C-007].

**Assessment.** D1: sound. Slope of the markers in Fig. 4b gives C = 1.00; R_xy within 5% of h/e² for about 2.4-4.5 T. Not explained: |R_xy| falls to about 60% of h/e² above 5 T. R_xx/R_xy symmetrization, excitation current and contacts are not stated. D3: gap. R_xx only, compressed colour scale, and the zero-field edge of Fig. 4f does not match Fig. 4e. Values read from colour maps carry about ±30% uncertainty; the difference at n ≈ −0.3×10^12 cm^-2 is a factor of two and in shape (no dip).

**Claims affected.** D-01, D-03, D-04, E-02, E-03.

**What would close it.** Line cuts and R_xy for D3; statement of symmetrization.

## Topic 5: Temperature dependence and activation

**What the paper does.** Fig. 3e, 3f; Δ = 0.78 meV from Supplementary Fig. 6.

**What standard practice requires.** Fit range and convention stated; activated law over that range [C-011].

**Assessment.** Gap: R is about 60 kΩ at 20 mK and 38 kΩ at 1.5 K (D2, 0.6 V/nm), so activation does not continue downward. No R(T) for D3.

**Claims affected.** C-02, C-04, E-01, E-04.

**What would close it.** R(T) from base temperature for D2 and D3, with current dependence.

## Topic 6: Availability

**What the paper does.** States Source Data and Supplementary Software files (p. 17).

**What standard practice requires.** Data and code reachable with the paper.

**Assessment.** Gap: none is on arXiv.

**Claims affected.** F-08, B-07.

**What would close it.** Ancillary files or a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | C-04, F-06; Topic 3 |
| P-3 | Controls shown in full | not enough detail to tell | F-04, F-05 |
| P-4 | Processing steps described | departs | Topic 4 |
| P-5 | Evidence in proportion | departs | F-01, E-04 |
| P-6 | Internal consistency | departs | E-02; Topic 1 |
| P-7 | Device count behind claims | departs | D-05, F-05 |
| P-8 | Chern assignment from fans | complies for D1; departs for D3 | Topic 4 |
| P-9 | Activation analysis | departs | Topic 5 |
| P-10 | Independent alignment check | departs | Topic 3 |
| P-11 | Model complete, gaps, convergence | departs | Topic 1 |
| P-12 | Angle law consistent with sources | departs | Topic 2 |

## Effect on verdicts

Phase 5 changed no verdict. Phase 7 extended Topic 1 and changed B-04, B-07 and B-06 (see `07_verification.md`).
