# Phase 5: Methods deep-dive

## Topic 1: preparation and structure

**What the paper does.** Electrochemical growth; single-crystal XRD at 150 K with refinement statistics and CCDC deposition (p. 5, SM p. 1).

**What standard practice requires.** Deposited structure with agreement factors (unverified judgement).

**Assessment.** Sound. The cell arithmetic reproduces (A-04). One gap: the relation to the 2025 report of BETS2AuCl2 [C-001] is given only in the SM.

**Claims affected.** A-01.

**What would close it.** A cell-parameter comparison with that report in the main text.

## Topic 2: resistivity measurement

**What the paper does.** Four-probe PPMS, temperature sweeps at four fields (Fig. 2; SM p. 1).

**What standard practice requires.** Crystal count, current, contact geometry, reproducibility; for anisotropic samples, a check that the voltage reflects the intended direction [C-013].

**Assessment.** Gap. The two crystal sizes carry the same direction label (A-06). No crystal count, current or contact layout is given. Zero-field ρ∥ has a step of about 13% near 58 K (about 0.0145 to 0.0128 Ω cm) and smaller kinks near 135 and 260 K; because of it the zero-field curve lies below the 25 kOe curve by about 10% even at 100 K, where field has little effect elsewhere. The 90 kOe ρ⊥ trace is noisy with two sets of points at 7–30 K. None of this is mentioned. The large effects the claims rest on are far bigger than these features.

**Claims affected.** B-02, B-04, B-07 (verdicts unchanged).

**What would close it.** Data from a second crystal of each geometry, the corrected SM sentence, current and contact details, and a note on the step.

## Topic 3: magnetoresistance analysis

**What the paper does.** Compares curve shapes with published α-(ET)2I3 behaviour in words.

**What standard practice requires.** Field sweeps, angle dependence, a functional form such as ρzz = A/(|B|+B0) [C-006], Hall data [C-015].

**Assessment.** Gap. From digitised points (reading error about ±3%; three fields; this review's calculation):

| T (K) | Δρ∥/ρ∥0 at 25, 50, 90 kOe | fitted exponent in B |
|---|---|---|
| 2 | 1.2, 4.1, 13 | 1.9 |
| 5 | 0.58, 1.3, 3.0 | 1.3 |
| 10 | 0.41, 0.61, 0.92 | 0.6 |
| 15 | 0.45, 0.68, 0.94 | 0.6 |
| 20 | 0.38, 0.65, 0.92 | 0.7 |
| 30 | 0.18, 0.38, 0.64 | 1.0 |

Kobara et al. report exponent 1.5 for T ≥ 17 K and below a crossover field that is about 0.2 T at 4 K, rises as T², and is about 5 T at 30 K [C-005]. At 10 and 15 K most fields here are above that range, so those rows are not a test. At 20 and 30 K the 25 and 50 kOe points give 0.8 and 1.1. Two points, in a different salt at ambient pressure, show a difference but do not disprove the Dirac reading. For ρ⊥ at 15 K (0.20, 0.13, 0.11 Ω cm at 2.5, 5, 9 T), a pure 1/B law would fall 3.6-fold from 2.5 to 9 T against 1.8 observed; an offset B0 of about 2 T brings it close at 5 T and predicts 0.08 at 9 T against 0.11, which a Zeeman contribution could explain. The data neither establish nor exclude the zero-mode form.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Dense field sweeps and angle dependence at fixed temperatures with a fit to the zero-mode formula, and Hall measurements.

## Topic 4: first-principles modelling

**What the paper does.** PBE with fully relativistic pseudopotentials, Wannier tight binding, cRPA (SM pp. 1–2).

**What standard practice requires.** Inputs that allow repetition; matched structures for comparisons; SOC scale consistent with independent estimates [C-008].

**Assessment.** Mostly sound: cutoffs, mesh and codes are given, the Wannier bands are shown against DFT, and the SOC scale agrees with [C-008]. Gaps: interlayer integrals are not tabulated (C-03); the I3 comparison uses a 30 K structure against 150 K for AuCl2 (the direction of the bias does not favour the stated conclusion); no low-temperature AuCl2 structure; pockets rest on meV-scale overlaps; no conductivity is computed.

**Claims affected.** C-03, C-05, D-05, D-06.

**What would close it.** An interlayer-integral table, a low-temperature structure, and a computed ρ(T) and anisotropy.

## Topic 5: availability

**What the paper does.** CCDC number; a GitLab repository for data and parameters (p. 5).

**What standard practice requires.** Data and parameters retrievable.

**Assessment.** Stated. The repository could not be reached from this run (network), so its content was not checked.

**Claims affected.** C-03.

**What would close it.** An archived copy with a persistent identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | not enough detail to tell | Topic 5 |
| P-2 | Code and analysis described | complies | Topic 4 |
| P-3 | Control without the signature | departs | claim D-01 |
| P-4 | Alternatives tested by measurement | departs | claims B-08, D-01 |
| P-5 | Independent lines of evidence | departs | claim D-02 |
| P-6 | Conclusions matched to results | departs | claims D-02, D-07 |
| P-7 | Values beyond known limits | complies | claim B-03 |
| P-8 | Same samples and values | departs | claims A-01, A-06 |
| P-9 | Numbers recomputable | complies | claims A-04, C-01 |
| P-10 | Figures show what text says | complies | claims C-04, C-05 |
| P-11 | Separate panels, separate data | complies | Topic 2 |
| P-12 | Sample count stated | departs | Topic 2 |
| P-13 | Effect sizes given | complies | claim B-04 |
| P-14 | Analysis choices disclosed | departs | Topic 2 |
| P-15 | Scatter fits the method | not enough detail to tell | Topic 2 |
| P-16 | Uncertainties carried | departs | claim B-01 |
| P-17 | Geometry factor described | departs | claim A-06 |
| P-18 | Processing described | not applicable | Fig. 2 shows unprocessed points |
| P-19 | Zero-mode form tested | departs | Topic 3 |
| P-20 | In-plane MR scaling | departs | Topic 3 |
| P-21 | Carrier density and mobility | departs | claim B-05 |
| P-22 | Current-path artefacts | departs | Topic 2 |
| P-23 | Zero-field comparison | complies | claim B-03 |
| P-24 | Refinement and deposition | complies | Topic 1 |
| P-25 | SOC consistent | complies | claim C-02 |
| P-26 | Matched structures | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
