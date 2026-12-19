# Phase 5: Methods deep-dive

## Topic 1: Device, gating and the (n, D) axes

**What the paper does.** One hBN-encapsulated, dual-graphite-gated Bernal BLG device with sputtered MoRe edge contacts, a 300 nm finger top gate, MoRe spacing ≈ 700 nm and lead length 2 µm (pp. 1–2; SI p. 9). n and D come from a parallel-plate model with capacitances from hBN thicknesses and a Dirac-point map (SI p. 9, Eqs. 1–2); the SI states a "possible uncertainty in the overall capacitance scale" that does not change the assignment of features.

**What standard practice requires.** An estimate of the capacitance uncertainty, and a calibration of the density against an independent measurement (quantum-oscillation fan diagram) in the same device; this is how [C-001] fixes its phases.

**Assessment.** Gap (minor). The construction is clear and the SI is candid about the scale uncertainty, but no number is given and the phase boundaries at the two displacement fields used (D = −1.2 and −1.0 V/nm) are not shown from this device. The geometry notation (W = 300 nm in Fig. 1, "the spacing W between the two SC leads" on p. 4) is inconsistent (Q-1).

**Claims affected.** C-01, C-04, D-01, D-07.

**What would close it.** Quantum-oscillation data on the device, a stated capacitance uncertainty, and a single definition of W in Fig. 1, the text and the SI model.

## Topic 2: Thermometry and extraction of I_c and R_N

**What the paper does.** Dilution refrigerator at 12 mK with filtering and shielding; 400 pA ac excitation with a lock-in; an Al SET gave 15 mK, called "most likely an underestimate" for the graphene (SI pp. 9–10). I_c, R_N and an effective T come from fits of dV/dI to the Ambegaokar–Halperin form at every point, with T between 10 and 50 mK and a median of 25 mK; four fits are shown (Fig. S2).

**What standard practice requires.** For sub-nA supercurrents with E_J/k_BT ≲ 1 the zero-bias resistance is a steep function of T: with R/R_N = 1/I₀²(E_J/k_BT), E_J = ħI_c/2e, a fixed dip implies an I_c proportional to T (my calculation, checked in Phase 7: 0.18, 0.44 and 0.89 nA at 10, 25 and 50 mK for an 8.5 % dip). The treatment of a finite ac excitation (400 pA here, comparable to I_c in the weak regions) and of the electromagnetic environment must be stated [AH: unverified benchmark, C-009].

**Assessment.** Gap. The temperature is fitted, not measured on the graphene, the spread is 10–50 mK, the AH fits are shown for four curves only, and the effect of the excitation is not stated. Changes in the fitted T from one pattern to the next would show up as apparent changes in I_c. The I_c scale in Fig. S7b (≈ 0.3 nA at n = −2.90, ≈ 0.5 nA with the caption's factor 1.6) is consistent with a 25 mK inversion of the dip (≈ 0.44 nA); which correction is applied where is not described.

**Claims affected.** B-02, B-03, C-03, D-05, F-03, F-05.

**What would close it.** The fitted T and its uncertainty at the densities of Figs. 2 and 4, the excitation amplitude convention, and fit residuals.

## Topic 3: Interference maps, the zero-bias proxy and normalization

**What the paper does.** Figs. 2c and 4d plot zero-bias dV/dI against (n, µ₀H) as a proxy for |I_c| ("low resistance corresponds to finite I_c", p. 4); Fig. 4a subtracts the median over field at each density and divides by the peak value; I_c(H) patterns are shown as dV/dI(I_DC, H) (Figs. 2d–f, 4b) and as AH I_c (Fig. S7b).

**What standard practice requires.** A monotonic relation between zero-bias resistance and I_c, which holds for the AH form at fixed T and R_N; amplitude-normalized plots are acceptable if the raw map is shown beside them.

**Assessment.** Sound for the high-contrast regions (Fig. 2c). The raw (4d) and normalized (4a) maps are shown, which is good practice; the normalization makes ≈ 10 Ω features near n ≈ −3.05 look as strong as 100 Ω ones, so the low-density 0–π evidence is the weakest part (D-05).

**Claims affected.** D-01, D-04, D-05, F-01.

**What would close it.** An I_c(H) map with uncertainties across n = −3.4 to −2.9 and the raw modulation amplitude marked on Fig. 4a.

## Topic 4: Interpreting the pattern sequence as a 0–π transition

**What the paper does.** Compares the sequence in Fig. 2c–f to a ballistic first-harmonic model (Fig. 2b), identifies the central-lobe minimum with QW ≈ π/2, and concludes π junction and TRSB (pp. 3–5). The model's parameters (L/W = 2.5, Δ₀/E_T = 2, T/E_T = 0.1) are given; the theory paper (Ref. 7) is unavailable.

**What standard practice requires.** A phase-sensitive test, or a second independent signature of 0–π (current–phase relation, half-integer Shapiro steps, I_c(T)); a computed Q(n) tied to the device's W; exclusion of lateral inhomogeneity and edge transport as the origin of the missing centre lobe [C-003, C-004].

**Assessment.** Gap. The model comparison is qualitative, no Q(n) is computed (D-07), the same signature appears over the whole of PIP2 and is called unexplained (G-01, G-02), and the reference "0" state is already non-uniform to some degree (central-lobe width ≈ 1.4 ± 0.3 times the side lobe against 2 for uniform). The sequence of patterns is well measured (Fig. 2c–f, S3, S6f).

**Claims affected.** D-02, D-03, D-05, D-07, E-01, G-02.

**What would close it.** An asymmetric SQUID across the transition, Q(n) from the Hartree–Fock Fermi surfaces, and an overlaid model fit.

## Topic 5: Dynes–Fulton inversion

**What the paper does.** I_c(B) from AH fits, signs alternating at each minimum, inverse Fourier transform assuming a real and symmetric J(y) and normal trajectories, with W_eff = W + 2λ for flux focusing (SI pp. 12–13, Eqs. 3–4, 13).

**What standard practice requires.** The assumptions stated and tested; for a real symmetric J the sign placement matters, and the spatial resolution is set by the field window [C-004; Dynes and Fulton, unverified benchmark C-010].

**Assessment.** Gap (minor). The assumptions are stated. The sign placement is flagged as ambiguous for n ≥ −2.60 in the SI caption, the W_eff or λ used is not given, and the 1.1 µm separation comes with no uncertainty (about ±0.3 µm from W_eff alone).

**Claims affected.** F-04, F-05.

**What would close it.** W_eff, the inversion repeated with alternative sign placements, and a resolution estimate.

## Topic 6: Quasiclassical and Hartree–Fock modelling

**What the paper does.** A quasiclassical Eilenberger model with an isospin self-energy gives I_n and the Andreev matrix Π_θ (SI Eqs. 5–6); a symmetry-restricted self-consistent Hartree–Fock calculation with ∼1900 k-points gives Fermi surfaces for SP-IVC (Fig. S8).

**What standard practice requires.** Comparing the energies of competing orders at the experimental (n, D) and extracting the quantity that enters the transport model (here Q(n)) [C-002].

**Assessment.** Gap. The algebra in the SI is consistent (C-07). The Hartree–Fock section reports no energies, only SP-IVC surfaces, no Q, and projects the self-energy onto the chosen sector at each step, so it cannot show that SP-IVC is the ground state. The central companion theory (Ref. 7) carries a placeholder identifier.

**Claims affected.** C-07, D-06, D-07, E-03.

**What would close it.** Hartree–Fock energies for all candidate orders, Q(n), and the companion theory made available.

## Topic 7: Replication, statistics and availability

**What the paper does.** One device; no repeated cooldown or second device is mentioned; no uncertainties on I_c, R_N, T, n, D or Q; many patterns shown in the SI (Figs. S3–S6); data "available upon request" (p. 7); no code statement.

**What standard practice requires.** At least a second device or cooldown for a new interferometric phenomenon, uncertainties on the headline numbers, and data in a repository (checklist card C-AVAILABILITY).

**Assessment.** Gap. The SI shows repeatability across 24 displacement fields (S5, S6f), which supports reproducibility inside one device, not across devices.

**Claims affected.** D-02, D-03, D-05, E-01.

**What would close it.** A second device and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis described or code available | departs | Topics 2, 5; B-03 |
| P-3 | Uncertainties on quantities | departs | B-02, B-03; Topic 2 |
| P-4 | Uncertainties carried through | departs | F-05; Topics 2, 5 |
| P-5 | Calibration described | complies | Topic 1; Topic 2 |
| P-6 | Control where effect absent | departs | D-02; Topic 7 |
| P-7 | Alternatives tested | departs | D-02, G-02; Topic 4 |
| P-8 | Processing steps described | not enough detail to tell | B-03; Topic 3 |
| P-9 | Raw next to processed | complies | D-05; Topic 3 |
| P-10 | Robustness to processing | departs | F-05; Topic 5 |
| P-11 | Evidence in proportion (tier-2 headlines) | departs | D-02, D-03 |
| P-12 | Independent lines of evidence | departs | D-02, D-03 |
| P-13 | Conclusions match results | departs | D-03, E-01, H-02, H-03 |
| P-14 | Values beyond limits (I_cR_N) | departs | B-04 |
| P-15 | Same geometry and numbers throughout | departs | B-04; Q-1; Topic 1 |
| P-16 | Numbers recomputable | not enough detail to tell | D-07, F-05 |
| P-17 | Figures show what text says | departs | C-02, C-04; G-01 |
| P-18 | Separate panels are separate data | complies | Phase 3 (Fig. 4a/4d disclosed as one data set, processed twice) |
| P-19 | Independent units stated | departs | Topic 7 |
| P-20 | Effect sizes with uncertainties | departs | D-04, D-05, F-05 |
| P-21 | Choices of shown patterns disclosed | not enough detail to tell | D-01; G-01 |
| P-22 | Scatter fits the measurement | not enough detail to tell | D-05; Topic 3 |
| P-23 | AH validity, I_c and T separated | departs | B-02, B-03; Topic 2 |
| P-24 | Phase-sensitive 0–π test | departs | D-02, D-03 |
| P-25 | Non-uniform current and domains excluded | departs | D-02, F-04 |
| P-26 | Dynes–Fulton assumptions tested | departs | F-04, F-05; Topic 5 |
| P-27 | Q(n) predicts the transition | departs | D-07, D-06 |
| P-28 | Competing orders compared in Hartree–Fock | departs | E-03; Topic 6 |

## Effect on verdicts

No verdict changed.
