# Phase 5: Methods deep-dive

## Reviewer recalculation (used in several topics)

The reviewer wrote a short Python/numpy script (kept outside the repository, in the session scratch area) that builds the J = 9/2 Stevens operators O20, O22, O40, O42, O44, O60, O62, O64, O66 (standard Stevens/Hutchings definitions, O44 = ½(J+⁴ + J−⁴)), diagonalises:
- the D2d Hamiltonian with Table IV (B20 = −0.775, B40 = 0.015, B44 = 0.058 K), and
- the C2v Hamiltonian with Table VI NdAlSi values,
and computes, with gJ = 8/11: doublet moments; single-ion χ(T) from Eq. 2 (N_A µB²/k_B = 0.3751 emu K/mol); Eq. 3 with λc = 1.539, λab = 1.113 mol/emu; M(B) from Eq. 6–7 with a self-consistent molecular field B + λM; and the angular charge density of Eq. 10 (m = 0 terms).

Results:
- NdGaSi levels 0, 16.16, 32.81, 63.15, 83.76 K; GS −0.986|7/2⟩ + 0.163|−1/2⟩ − 0.038|−9/2⟩ (97.3%); mc = 2.460 µB, ma = mb = 0.129 µB. Matches Tables V and the text (E-10).
- NdAlSi (Table VI): GS 0.872|9/2⟩ + 0.395|5/2⟩ − 0.217|1/2⟩ + 0.19|−3/2⟩ + 0.01|−7/2⟩; mc = 2.751, ma = 0.219, mb = 0.490 µB; ⟨5/2|H|9/2⟩ contributions 2.2 (B22), −15.2 (B42), −7.8 (B62) K; separation 46.6 K. Matches the text (F-02, F-03).
- (χ − χ0)⁻¹ from Table IV with λ (units 10² mol Oe/emu): 100 K: c 0.53, a 0.65; 200 K: c 1.13, a 1.26; 300 K: c 1.73, a 1.87. Fig. 4b shows ≈ 0.5/0.68, ≈ 0.95/1.35 and ≈ 1.33/2.03 (E-02).
- M(B ∥ c) at 2 K with molecular field: 2.45 µB (1 T), 2.48 (3 T), 2.50 (9 T). At 15 K: 0.32 (1 T), 0.90 (3 T), 1.98 (9 T); M(B ∥ a) at 15 K, 9 T: 1.16 µB (Fig. 4d: ≈ 1.13). (E-04, E-07)
- Charge density (pole/equator): NdGaSi 0.41/0.22 (prolate), NdAlSi 0.14/0.26 (oblate) (E-12).

## Topic 1: CEF determination from bulk data

**What the paper does.** Fits B20, B40, B44 (B60 = B64 = 0 fixed), λc, λab and χ0 to χc(T), χa(T) and Cm(T) above TC (Sec. IV.A); no uncertainties, residuals, fit range, weights or χ0 values; uniqueness deferred to the SI; one repeat on a second crystal of the same batch (SI).

**What standard practice requires.** A CEF level scheme for a Kramers ion with five doublets is normally fixed by INS (energies and transition intensities), with bulk data as cross-checks; [50] did this for NdAlSi and still had unresolved levels [C-001]. Fits should report parameter uncertainties, correlations, and the effect of fixed parameters (P-36–P-39, P-44, P-45).

**Assessment.** Gap. Tables IV and V are mutually consistent, but the Table IV parameters do not reproduce the χ curves of Fig. 4b (E-02), the ground state does not carry the measured moment (E-04), and the D2d form and B6m = 0 are assumed rather than tested (E-11, A-06). The derived GS purity, which the headline rests on, is therefore not secured.

**Claims affected.** E-01, E-02, E-04, E-07, E-08, E-11, F-06, F-09, G-01, G-02.

**What would close it.** INS on NdGaSi; a refit with B60, B64 free and parameter uncertainties; fit curves regenerated from the reported parameters with χ0 values given.

## Topic 2: Consistency of the moment between techniques

**What the paper does.** Reports 2.9 µB (M(B ∥ c), 2 K), 3.031 µB (SCND, 5 K, no uncertainty) and a CEF GS moment of 2.46 µB, calling the last "slightly smaller" and attributing it to the point-charge model.

**What standard practice requires.** Quantities obtained in different ways should agree within stated uncertainties, or the disagreement should be explained by the model actually used (P-10, P-15, P-43).

**Assessment.** Gap. The SCND and magnetization values agree with each other (C-08), which is a point in the paper's favour. Both exceed the maximum a ≥ 97% |±7/2⟩ doublet can carry (≈ 2.55 µB) by 14–19%, and the mean-field model of the paper cannot raise the c-axis moment of that doublet (2.50 µB at 9 T). The offered explanation does not apply because the fit is not a point-charge model (E-08).

**Claims affected.** E-04, E-08, F-06, G-02.

**What would close it.** An uncertainty on the SCND moment; a CEF + exchange calculation of the ordered moment; an alternative CEF scheme consistent with ≈ 3 µB.

## Topic 3: Single-crystal neutron diffraction

**What the paper does.** SXD time-of-flight Laue data at 5–300 K, I > 3σ, Jana2020 refinement with isotropic Becker–Coppens extinction; representational analysis (Table I); I41/am′d′ refinement (Table II); (0 −2 0) order parameter (Fig. 2b).

**What standard practice requires.** Symmetry analysis plus refinement of the alternative models with agreement factors; moment with uncertainty and stated normalisation (P-22–P-25, P-40).

**Assessment.** Sound for the qualitative structure: magnetic origin of the intensity shown by its temperature dependence, symmetry analysis done, k = 0 FM along c supported by several lines (C-09). Gaps: no agreement factors for alternative models (C-05), in-plane components imposed by symmetry rather than tested (C-07), no uncertainty on mc (C-06), high GoF and wR without discussion, 300 K model comparison only in the SI (A-02).

**Claims affected.** A-02, C-05, C-06, C-07.

**What would close it.** A table of refinements for all Table I models; mc with its uncertainty; the SI structural refinement.

## Topic 4: EXAFS analysis

**What the paper does.** Transmission Nd L3 at room temperature; k range 2–10 Å⁻¹; FEFF6 paths from the crystallographic structures; N fixed; fitted R and σ² for five paths per compound (Table III).

**What standard practice requires.** k weight, R range, S0², ΔE0, R-factor, number of variables vs independent points, parameter correlations; for a mixed site, separate paths for each scatterer type; temperature dependence to separate static and thermal σ² [P-30–P-32].

**Assessment.** Gap in reporting. The qualitative difference between compounds is clear (D-02). The quantitative conclusions (0.045 Å spread "reflecting D2d", static disorder) depend on undocumented fit choices; the estimated number of independent points (≈ 13) is close to the number of fitted parameters; Ga and Si are fitted as one scatterer; no temperature dependence.

**Claims affected.** D-03, D-05, D-06, F-10.

**What would close it.** Full fit statistics; Nd–Ga and Nd–Si paths; D2d-constrained vs free fits; low-temperature data.

## Topic 5: Magnetometry and specific heat

**What the paper does.** VSM M(B) and FC χ(T) at 0.02 T; relaxation Cp with LaGaSi phonon reference; Cm and Sm by integration from ≈ 2 K.

**What standard practice requires.** Sample masses, orientation accuracy, demagnetisation correction; phonon subtraction with mass/Debye scaling and its uncertainty; up/down sweeps for a first-order claim (P-4, P-26–P-29, P-21).

**Assessment.** Partly sound: the transition is seen in Cp, χ and neutrons (B-01), and the entropy reaches the expected R ln 10 (E-06). Gaps: no masses or demagnetisation correction (affects Bc and the 2.9 µB value), no up/down sweeps (B-03), unscaled LaGaSi subtraction with LaGaSi above NdGaSi at 100–250 K (Fig. 4a), Cm shown only to 80 K.

**Claims affected.** B-03, B-04, E-05, E-06.

**What would close it.** Masses and demag factors; hysteresis loops through 7.9 T; scaled phonon subtraction with an error band.

## Topic 6: Samples and characterisation of disorder

**What the paper does.** Uses crystals from [46]; EDS performed but not reported; single-crystal XRD in [46]; SCND 300 K comparison in SI; EXAFS.

**What standard practice requires.** Reported composition, homogeneity, and for a paper whose thesis is disorder, a quantified degree of disorder and its local character (P-13, P-19, P-20, P-33, P-34).

**Assessment.** Partly sound: the average structure is established in [46] (A-01). Gaps: no composition or homogeneity data here; the local (not average) environment of Nd, central to the CEF argument, is not characterised (A-06); only one ordered/disordered pair, differing in chemistry (A-08).

**Claims affected.** A-02, A-06, A-08, G-01.

**What would close it.** EDS results; diffuse-scattering or PDF analysis of local Ga/Si order; a compositional or annealing series.

## Topic 7: Availability of data, code and supplementary material

**What the paper does.** No data or code statement; the CEF code is custom (AI-assisted, author-verified) and not released; the SI is cited for several results but not included and not on arXiv.

**What standard practice requires.** Data for the main figures and the analysis code, or a description sufficient to re-implement (P-1, P-2).

**Assessment.** Gap. The reviewer could re-implement the CEF calculation from the equations given, which is how E-02 and E-04 were checked; the fit itself (χ0, weights, ranges) cannot be reproduced.

**Claims affected.** A-02, E-01, E-02, E-09.

**What would close it.** Public SI, raw χ, M, Cp data and the fitting notebook.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | CEF code or full description | departs | Topic 7; E-01 |
| P-3 | Uncertainties stated | departs | C-06; Topic 1; Topic 4 |
| P-4 | Magnetometer calibration/normalisation | not enough detail to tell | Topic 5 |
| P-5 | Control comparison | complies | NdAlSi measured alongside (Fig. 1a, Fig. 3); A-08 |
| P-6 | Alternatives to interpretation tested | departs | A-08, F-06, F-09 |
| P-7 | Tier-3 evidence strength | departs | F-09, G-01 |
| P-8 | Independent lines per headline | complies | B-06, C-09 (structure, order); departs for E-04 (one analysis) |
| P-9 | Conclusions match results | departs | F-09, G-01, G-02 |
| P-10 | Values beyond model limits | departs | E-04 (moment > GS maximum) |
| P-11 | Processing steps described | departs | Topic 1 (χ0), Topic 4 |
| P-12 | Robustness to processing | not enough detail to tell | Topic 4; E-06 |
| P-13 | Samples and which used where | departs | Topic 6 |
| P-14 | Analysis choices disclosed | complies | B6m = 0 disclosed (E-01) |
| P-15 | Same quantity, same value | departs | Topic 2 |
| P-16 | Numbers recomputable | complies | E-10, F-03, Tables IV–V consistent; departs for Fig. 4b (E-02) |
| P-17 | Figures show what text says | departs | E-02 (Fig. 4b), E-07 (Fig. 4d) |
| P-18 | Long-range bulk order | complies | C-04 |
| P-19 | Order in main phase | not enough detail to tell | Topic 6 |
| P-20 | Disorder quantified and tested | departs | A-06, Topic 6 |
| P-21 | Order parameter; transition order | complies for order parameter (C-02); departs for FOMT (B-03) | B-03, C-02 |
| P-22 | Magnetic origin of scattering | complies | C-02, C-03 |
| P-23 | Alternative magnetic models refined | departs | C-05, C-07 |
| P-24 | Moment normalisation | not enough detail to tell | C-06 |
| P-25 | Absorption/background in SCND | not enough detail to tell | C-01 |
| P-26 | Demagnetising correction | departs | Topic 5; B-04 |
| P-27 | χ(T) fit range and terms | departs | E-02 |
| P-28 | Phonon subtraction, entropy | not enough detail to tell | E-05, E-06 |
| P-29 | Cp mass, addenda, fit quality | not enough detail to tell | Topic 5 |
| P-30 | XAS sample thickness, uniformity | not enough detail to tell | D-02 |
| P-31 | XAS calibration and references | departs | D-01 |
| P-32 | EXAFS fit details | departs | Topic 4 |
| P-33 | Composition measured | departs | A-01, Topic 6 |
| P-34 | Single grain for anisotropy | not enough detail to tell | Topic 6 |
| P-35 | Structure refinement shown | not enough detail to tell | A-02 (SI) |
| P-36 | Free parameters vs data; model form | departs | E-01, E-11 |
| P-37 | Parameter correlations | departs | E-01 |
| P-38 | Residuals and goodness of fit | departs | E-02, E-07, C-05 |
| P-39 | How fit uncertainties obtained | departs | C-06, Topic 1 |
| P-40 | Facility configuration, software | complies | Sec. II (SXD, SXD2001, P64, Athena/Artemis) |
| P-41 | Replicates independent | departs | E-09 (same batch, SI) |
| P-42 | NdGaSi vs NdAlSi methods comparable | departs | F-01 (INS vs bulk fits) |
| P-43 | GS reproduces ordered moment | departs | E-04, E-08 |
| P-44 | CEF by spectroscopy / uniqueness | departs | E-01, F-01 |
| P-45 | Site symmetry; sixth-order truncation tested | departs | E-01 (B6m fixed, not tested) |
| P-46 | Average vs local symmetry for CEF | departs | A-06, E-11 |

## Effect on verdicts

No verdict changed.
