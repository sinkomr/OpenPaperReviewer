# Phase 5: Methods deep-dive

## Topic 1: Anomalous Hall extraction

**What the paper does.** Zero-field intercept of high-field σ_zx (p. 4, Fig. 3b).

**What standard practice requires.** Extrapolation where M is saturated, or a fit of ρ = R0B + R_S M with measured M [C-001, C-002].

**Assessment.** The paper takes the zero-field intercept of the high-field σ_zx. With ρ_H = R0 B + S M, a straight line fitted over a window gives intercept S (M − B dM/dB), which equals S·M_s only if M is saturated. The window is not stated. At T ≤ 2 K in-plane M is nearly saturated above 2 T, so the value is sound there. At 10 K it is not.

**Reviewer calculation.** Points read from Fig. 2a (grey 10 K and darkest blue curves) and Fig. 3a at B = 1–6.5 T (M to ±0.02 µB, ρ to ±0.002 µΩ cm):

| B (T) | 1 | 2 | 3 | 4 | 5 | 6 | 6.5 |
|---|---|---|---|---|---|---|---|
| M 10 K (µB) | 0.19 | 0.36 | 0.51 | 0.68 | 0.80 | 0.92 | 0.97 |
| ρ_zx 10 K (µΩ cm) | 0.022 | 0.041 | 0.063 | 0.080 | 0.099 | 0.114 | 0.123 |
| M low T (µB) | 1.33 | 1.36 | 1.38 | 1.40 | 1.41 | 1.43 | 1.44 |
| ρ_zx low T (µΩ cm) | 0.108 | 0.124 | 0.136 | 0.143 | 0.152 | 0.161 | 0.166 |

Least squares for ρ = R0 B + S M: low T: R0 = 0.0085 µΩ cm/T, S = 0.0775 µΩ cm/µB (largest residual 0.0036). 10 K: R0 = 0.0086, S = 0.0690 (largest residual 0.0021). Linear extrapolation from 4–6.5 T at 10 K gives 0.013 µΩ cm, which divided by (27 µΩ cm)² is 18 S/cm, matching the paper's trend; at low T it gives 0.106, or 162 S/cm, matching the paper.

**Sensitivity.** At 10 K, M is nearly linear in B over part of the range, so R0 and S are correlated. With 4 % scale errors and point noise (20,000 trials) the 68 % range is S = 0.043–0.085 and R0 = 0.0062–0.0127. Holding R0 at 0.0075, 0.0085 or 0.0095 gives S = 0.076, 0.070, 0.064. The conclusion that the coefficient does not fall five-fold depends on R0 not changing strongly between 0.5 and 10 K. A measurement showing R0 rising to about 0.015 µΩ cm/T at 10 K would overturn it. Carried to saturation (S × 1.44 µB), the 10 K value would correspond to about 135 S/cm.

**Check on vector coordinates (Phase 7).** Figs. 2a, 3a and 3b are vector drawings, so curve coordinates were read directly. At 10 K, R0 = 0.0063–0.0069 and S = 0.081–0.085 (R0 free), or S = 0.071–0.073 (R0 = 0.0085), against 0.072–0.078 and 0.074–0.076 at low T. The 10 K intercept is 0.016 µΩ cm for a 4–6.5 T window and 0.031 for 7–8.9 T. These replace the hand-read values above where they differ.

**Claims affected.** B-05, B-06, B-12, B-08.

**What would close it.** R0 and R_S at each T with M(H) of the Hall crystal.

## Topic 2: Scaling analysis

**What the paper does.** Reads mechanisms from σ_A against σ_xx in one crystal while varying T (Fig. 3c).

**What standard practice requires.** Variation of residual resistivity across samples [C-001].

**Assessment.** Gap. σ_xx spans 3.70–3.90×10⁴ S/cm (5 %). No exponent can be fitted over this range. The relevant variable for separating skew from scattering-independent terms is the residual conductivity, varied across samples [C-001].

**Claims affected.** B-07, B-08, B-09.

**What would close it.** Crystals spanning a factor of three or more in residual conductivity.

## Topic 3: Tensor inversion

**What the paper does.** σ_zx = −ρ_zx/ρ_xx², assuming ρ_xx ≈ ρ_zz (p. 7).

**What standard practice requires.** Both diagonal components in an anisotropic crystal.

**Assessment.** Gap. For tetragonal symmetry and H ∥ b, σ_zx ≈ −ρ_zx/(ρ_xx ρ_zz). ρ_zz was not measured. A ρ_zz/ρ_xx of 0.5–2 would move the quoted 160 S/cm to 320–80 S/cm. This is an illustrative range, not an estimate for this compound.

**Claims affected.** B-04, C-07.

**What would close it.** Measure ρ_zz.

## Topic 4: Samples and characterization

**What the paper does.** Flux growth, EDS, powder XRD (p. 6); more than one crystal used (p. 7). Growth is described well.

**What standard practice requires.** Crystals identified per figure, with composition and disorder measures.

**Assessment.** Gap. Fig. 1f and Fig. S2b give zero-field ρ at 2 K of about 26.2 and 24.2 µΩ cm and differ in shape. The number of crystals and their assignment to figures are not given. No composition, lattice parameters or RRR are tabulated.

**Claims affected.** A-07, B-09.

**What would close it.** A sample table.

## Topic 5: DFT and Berry curvature

**What the paper does.** GGA+SOC bands and a Wannier AHC (p. 7). Codes and basis cutoffs are stated.

**What standard practice requires.** Correlation treatment for Kondo claims [C-005], convergence, and k-resolved curvature for attribution.

**Assessment.** Gap. Stated: WIEN2k, VASP, GGA+SOC, RKmax 9.5, muffin-tin radii. Not stated: k-meshes, Wannier projections and disentanglement, any U, the ordered moment obtained, and which code produced Figs. 4b and S6. The flat bands in Fig. 4b lie mostly 0.1–0.8 eV above E_F. No calculation resolves the Berry curvature in k.

**Claims affected.** C-02, C-03, C-07, C-09.

**What would close it.** DFT+DMFT and a Berry-curvature map.

## Topic 6: Data and code availability

**What the paper does.** Data "available from the corresponding author upon request" (p. 7).

**What standard practice requires.** A repository for the main data and analysis.

**Assessment.** Gap. "Available on request"; no repository and no code. The AHE analysis could not be checked from data and had to be digitized.

**Claims affected.** none directly.

**What would close it.** Deposit data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties on derived values | departs | B-03, B-04 |
| P-3 | Null comparison for AHE | departs | C-08 |
| P-4 | Alternatives tested | departs | B-09, C-09 |
| P-5 | Extrapolation robust | departs | Topic 1 |
| P-6 | Evidence for exceptional claims | departs | C-03, D-02 |
| P-7 | Conclusions match results | departs | C-03, C-07 |
| P-8 | Values recompute and agree | departs | B-03, A-06 |
| P-9 | Text matches figures | departs | A-07 to A-10 |
| P-10 | Crystals identified | departs | Topic 4 |
| P-11 | R0, R_S fit with M | departs | Topic 1 |
| P-12 | Wide enough σ_xx range | departs | Topic 2 |
| P-13 | ρ_zz measured | departs | Topic 3 |
| P-14 | Correlation treatment in DFT | departs | C-02, C-03 |
| P-15 | Berry curvature attributed | departs | C-09 |

## Effect on verdicts

No verdict changed.
