# Phase 5: Methods deep-dive

## Topic 1: Structure and strain

**What the paper does.** Symmetric θ–2θ scans (Figs. 1, 1S); V = a²c with a the substrate parameter (Table 1); φ-scan and TEM cited, not shown.

**What standard practice requires.** Reciprocal-space maps for in-plane parameters and coherence, with film thickness [C-002, C-001].

**Assessment.** Sound: single out-of-plane orientation and c values. Gap: strain state and volume are assumed; thickness of these films is not given.

**Claims affected.** A-05, A-06, A-07, E-03.

**What would close it.** Asymmetric maps and thickness for all five films.

## Topic 2: AFM and XPS

**What the paper does.** One 5×5 µm image per film (three shown); XPS of four films with two-doublet Ir 4f fits.

**What standard practice requires.** Fit constraints, residuals and alternative line shapes [C-010]; sensitivity factors for atomic ratios.

**Assessment.** Sound: XPS settings are stated in detail and the Sr 3d doublet is visible in Fig. 4S. Gap: Fig. 3c duplicates Fig. 3b; moments of the height distribution are impossible; no fit constraints, uncertainties or sensitivity factors.

**Claims affected.** A-09, A-10, A-11, B-03 to B-09.

**What would close it.** Correct panel, fit table with uncertainties, height histograms.

## Topic 3: Resistance fits

**What the paper does.** Nine-parameter Eq. (1) with s fixed at 0.225 (Table 3).

**What standard practice requires.** An equation that reproduces the curves, identifiable parameters with uncertainties and a stated fit range [C-001, C-002].

**Assessment.** Gap. The printed equation with Table 3 does not give the data; reversing the logarithm repairs four of five rows. Only R0 + c ln T3 (or R0 − c ln T3), q/T1², p/T2⁵ are identifiable. The Kondo numerator has wrong units. The stated fit range (4.2–300 K) differs from the measurement ranges (".2–300", 2–300 K).

Reviewer's recomputation (Ω, 5 K / 300 K):

| Film | Fig. 4a | Eq. (1) as printed | With ln(T/T3) |
|---|---|---|---|
| STO | 60 / 74 | 82 / 35 | 60 / 74 |
| NdGaO3 | 275 / 285 | 300 / 234 | 274 / 288 |
| LSAT | 208 / 223 | 264 / 202 | 250 / 228 |
| LaAlO3 | 150 / 155 | 157 / 138 | 151 / 155 |
| PMN-PT | 57 / 57 | 59 / 56 | 57 / 57 |

**Claims affected.** C-01 to C-06.

**What would close it.** The fitting code, the equation used, uncertainties, and field-dependent data.

## Topic 4: Consistency between transport measurements

**What the paper does.** Montgomery four-probe (Fig. 4) and Hall bars (Figs. 6, 7).

**What standard practice requires.** One sheet resistance per film, or an explanation.

**Assessment.** Gap: same substrates, sheet resistances 5–16 times apart; thickness and geometry not given for Fig. 4.

**Claims affected.** C-09, and any number taken from Table 3.

**What would close it.** Film list with thickness, and one film measured both ways.

## Topic 5: Magnetotransport and the bilayer

**What the paper does.** MR and Vxy at 10 K on three samples; current not stated; single-band neff.

**What standard practice requires.** Stated current, two-band analysis [C-004], matched-thickness controls, field and temperature dependence of low-field MR [C-008].

**Assessment.** Sound: smooth, linear Hall traces; up and down MR sweeps overlap. Gap: no matched control; Eq. (2) has a sign error; parallel conduction of films like those measured does not give the data (D-08).

**Claims affected.** D-01 to D-09, E-04.

**What would close it.** Controls at equal thickness; magnetotransport on more than one substrate.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** One film per condition; no uncertainties in Tables 1–3 (Fig. 2S shows error bars on V, unexplained); no data statement.

**What standard practice requires.** Stated sample counts, uncertainties and data access (core checklist cards).

**Assessment.** Gap.

**Claims affected.** A-03, B-03, C-03, E-03.

**What would close it.** Replicates, uncertainties and deposited curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | Topic 6; B-03 |
| P-3 | Comparison without effect | departs | D-07, E-02 |
| P-4 | Alternatives measured | departs | C-02, E-06 |
| P-5 | Fit procedures described | departs | Topics 2, 3 |
| P-6 | Conclusions match results | departs | E-02 to E-07 |
| P-7 | Same values everywhere | departs | A-04, B-01, C-09, D-05 |
| P-8 | Derived numbers recompute | departs | C-01, C-05, A-06 |
| P-9 | Figures show text, distinct data | departs | A-10, B-06, D-01 |
| P-10 | Sample numbers | departs | Topic 6 |
| P-11 | Established limits | departs | A-09, D-06 |
| P-12 | In-plane parameters measured | departs | Topic 1 |
| P-13 | Model reproduces data | departs | Topic 3 |
| P-14 | Ir 4f model and valence | departs | B-02, B-04 |
| P-15 | Multiband Hall with current | departs | D-04 |
| P-16 | Low-field MR tested | departs | D-01, D-07 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed C-05, C-09, D-05 and D-08 (see 07_verification.md).
