# Review of "Strongly coupled ultracompressed self-cavity plasmon polaritons at millikelvin temperatures"

| | |
|---|---|
| Paper | arXiv:2610.00473v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supplementary Information that the paper refers to was not available, and several quantitative claims could not be judged for that reason.

## 1. Summary

The paper couples van der Waals heterostructures to slow superconducting NbN cavities and reads their spectra at about 10 mK with a voltage-biased Josephson junction. The platform works: a bare cavity shows clear harmonics that a circuit model fits well, and gate-dependent graphene features appear in two graphene devices. The quantitative physics claims go further than the main text shows. Strong coupling is inferred from an anomaly of one cavity mode, with no line cut, coupling rate or linewidths; underdamping at 0.04 THz and the 10-15 ps lifetime have no line-shape analysis; the edge-scattering argument does not show an edge limit; and the comparison with metal-gated devices is with room-temperature data. The single most important gap is that no line cut, linewidth or coupling rate is shown.

**In plain language.** The authors built a tiny superconducting box that traps slow electrical waves and a way to listen to it at very low temperature. The listening method evidently works. The statement that two kinds of waves mix strongly is not yet demonstrated by what is shown. Some comparisons and formulas need correction.

## 2. What the paper establishes

- A junction-based spectrometer resolves cavity resonances in NbN structures (A-01), operated at 10 mK (A-02), using the standard tunnelling relation (A-06).
- The cavities are deeply subwavelength, with volume compression of order 1e7 by the scales of Fig. 1a, probably more; the definition and dimensions are not stated (B-04).
- The bare NbN/hBN/NbN cavity has harmonic modes near 50, 105 and 150 GHz (B-06), a phase velocity of about 3.4e6 m/s for a 34 µm cavity (B-03), and is described well by a circuit model over 10-150 GHz (B-07).
- In the bilayer, gate-dependent features are consistent with screened graphene plasmon harmonics (C-02), and an RPA model with chosen Lk and ε is consistent with the velocities (C-03), which come within about a factor of 2 of vF (C-04).
- The trilayer shows fixed cavity and coupler features and dispersing graphene features (D-02).
- A thin normal-metal broadside line would be overdamped (D-01), and further field enhancement is possible within the calculated range (E-03).
- No earlier Josephson spectroscopy of a van der Waals heterostructure was found in a limited search (A-07).

The bare-cavity data and fit (Fig. 2) are the strongest part of the work.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Coupling is shown only as an anomaly of one mode; strong coupling is not demonstrated (D-04, D-05, E-01)

Fig. 4b shows one cavity feature near 172 GHz disturbed at gate voltages of a few volts. No g, linewidth, splitting or line cut is given. Approximate cuts rebuilt by this review from the colour scale show, at about 2.5-3.5 V of either sign, two broad shallow minima near 170 and 180 GHz; their separation (about 10 GHz) is of the order of their widths (roughly 5-15 GHz, depending on the background), the upper one does not visibly disperse, and elsewhere one minimum dominates (indicative only). The authors can point to the arrows, the expected crossing (Fig. 4c) and the simulation (Fig. 4d), and the data do not rule out marginal strong coupling. Strong coupling means a coupling rate exceeding the losses [C-009], and that comparison is not made. The simulated crossing is near 184 GHz. What stands: a gate-symmetric anomaly consistent with interaction between a cavity mode and a graphene mode. Resolve with line cuts, a two-mode fit and a gate-to-density calibration.

#### I-2: Lifetime and underdamping rest on visual agreement and unsupplied material (C-05, D-08, C-09)

10 ps and 15 ps are simulation inputs compared by eye; the bound is in the Supplementary Information. The 40 GHz feature is faint and broad (Fig. 4b, 18-times-saturated panel). Underdamping there follows from the model τ (ωτ about 2.5 for 10 ps), not from a measured width. The values are not implausible: an earlier resonant GHz experiment implies about 7 ps [C-005]. Resolve with fitted line shapes.

#### I-3: The edge-scattering limit is not shown (C-07)

The paper's test is vp τ/L ≈ 1. Edge-limited momentum relaxation of carriers is set by the Fermi velocity: vF τ is 10-11 µm for 10 ps (15-17 µm for 15 ps), not comparable to the 34 µm length. Loss of the wave at the cavity ends could be meant, but no mechanism or size dependence is shown, and a width near 10-17 µm, not stated, could also give an edge limit. Kipp et al. use the electronic mean free path and device width [C-004]. Resolve with the width and a size series.

#### I-4: The 30-40 times lifetime advantage is not established (C-08)

The cited THz study that states lifetimes reports 0.5-1 ps at room temperature [C-001], 10-30 times shorter than 10-15 ps; the other images plasmons over a metal layer in ambient conditions, and the text read states no lifetime [C-002]. Temperature and frequency differ, so the metal counter-plate is not isolated as the cause. A cryogenic GHz device with a metal electrode implies about 7 ps [C-005]. Resolve with a normal-metal control at millikelvin and sub-THz.

## 4. Minor and cosmetic points

- B-02: vp ∝ (εLk/d)^-1 is dimensionally a velocity squared; the exponent should be -1/2.
- C-10: q = π/(34 µm) should be 3π/(34 µm) for the 3λ/2 mode, and "Fig. 3c" for the peak tracking should be 3b.
- B-01: superconducting parallel-plate slow-wave lines date to at least 1961 [C-006]; the geometry itself is not new.
- A-08: the demonstrated band is below 0.2 THz, and on-chip THz had already seen a cavity-graphene anticrossing at 20 K [C-004].
- A-04: sub-GHz resolution is plausible from earlier work [C-008] but not measured here.
- A-03, A-05, B-09, D-06, C-06: evidence unsupplied or dependent on an unsettled value.
- B-05: the field advantage is one to two orders, depending on the reference strip line.
- B-08: no quality factor or loss value is reported.
- C-01: the 120 GHz bilayer mode is weak; "prominent" and "drops sharply" overstate it.
- B-04: state the mode-volume definition and the device dimensions.
- D-03, D-07: not every harmonic is visible; the trilayer model is off by up to about 12 GHz.
- E-02: no transport data accompany the simultaneous-measurement statement.
- Graef et al. [C-005], resonant GHz graphene plasmons at cryogenic temperature, would be a natural citation.

## 6. References

[46] supports shorter lifetimes in other conditions, not the stated factor or cause (C-001). [47] supports the nonlocal theory with a metal screen; no lifetime was found in the version read (C-002). [49] was read only as an abstract and could not be judged for lifetime (C-003). [28], [30] and [32] support their uses (C-004, C-007, C-008). Most other references were not checked.

## 7. Methods

The read-out principle is standard and the bare-cavity fit is sound. Gaps: no spectrometer linewidth or extraction detail in the main text; no fitted parameters or uncertainties; no line-shape analysis for lifetime or coupling; no size or metal-plate control; no data statement.

## 8. What would settle the open questions

1. Line cuts near 40 GHz and across the 170 GHz crossing with fitted frequencies and widths, and g compared with them (smallest set, together with item 2).
2. The τ extraction with an interval.
3. Device widths and a second size.
4. The Supplementary Information and raw I-V data.
5. A measured emission linewidth.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: new platform for realizing and probing | established |
| B-04: volume compression of order 1e7 | established |
| C-09: underdamped polaritons down to 0.04 THz | established in part |
| D-04: avoided crossings with cavity modes | established in part |
| D-05: strong coupling | established in part |
| E-01: unique platform for strong coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | New platform demonstrated | 2 | Supported | none | High |
| A-02 | Base temperature | 1 | Supported | none | Medium |
| A-03 | Lower heat load and peak field | 2 | Cannot Evaluate | Minor | Medium |
| A-04 | Frequency resolution | 2 | Partially Supported | Minor | Medium |
| A-05 | Couplings of 1-2 µeV | 2 | Cannot Evaluate | Minor | High |
| A-06 | Current-impedance relation | 1 | Supported | none | Medium |
| A-07 | First application to vdW systems | 2 | Supported | none | Low |
| A-08 | First viable approach at THz and mK | 2 | Partially Supported | Minor | Medium |
| B-01 | Novelty of broadside geometry | 2 | Partially Supported | Minor | Medium |
| B-02 | Velocity scaling formula | 1 | Contradicted | Minor | High |
| B-03 | Phase velocity 3.4e6 m/s | 2 | Supported | none | Medium |
| B-04 | Volume compression of 1e7 | 2 | Supported | none | Medium |
| B-05 | Vacuum field two orders larger | 2 | Partially Supported | Minor | Medium |
| B-06 | Mode assignment | 1 | Supported | none | High |
| B-07 | Circuit model fit | 1 | Supported | none | Medium |
| B-08 | Low loss and high Q | 2 | Partially Supported | Minor | Medium |
| B-09 | Two-dimensional mode | 1 | Cannot Evaluate | Minor | High |
| C-01 | Gate-tunable bilayer mode | 2 | Partially Supported | Minor | Medium |
| C-02 | Bilayer harmonic assignment | 2 | Supported | none | Medium |
| C-03 | RPA agreement with velocities | 2 | Supported | none | Medium |
| C-04 | Velocity within factor of 2 of vF | 2 | Supported | none | Medium |
| C-05 | Relaxation time 10 ps | 3 | Cannot Evaluate | Major | Medium |
| C-06 | Comparable to longest reported | 3 | Cannot Evaluate | Minor | Medium |
| C-07 | Edge-scattering limit | 2 | Unsupported | Major | Medium |
| C-08 | 30-40 times longer than metal-gated devices | 2 | Unsupported | Major | High |
| C-09 | Underdamped polaritons at 0.04 THz | 2 | Partially Supported | Major | Medium |
| C-10 | Wavevector used for velocities | 1 | Contradicted | Minor | High |
| D-01 | Normal metal would not support modes | 1 | Supported | none | Medium |
| D-02 | Dispersing and fixed modes | 1 | Supported | none | High |
| D-03 | Harmonic-by-harmonic identification | 2 | Partially Supported | Minor | Medium |
| D-04 | Avoided crossing | 2 | Partially Supported | Major | Medium |
| D-05 | Strong coupling | 2 | Partially Supported | Major | Medium |
| D-06 | Coupler-graphene hybridization | 2 | Cannot Evaluate | Minor | High |
| D-07 | Trilayer model accounts for modes | 2 | Partially Supported | Minor | High |
| D-08 | Trilayer lifetime 15 ps | 3 | Cannot Evaluate | Major | Medium |
| E-01 | Platform for strong coupling | 2 | Partially Supported | Major | Medium |
| E-02 | Simultaneous transport | 2 | Unsupported | Minor | High |
| E-03 | Further field enhancement | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Barcons Ruiz et al. | full_text | confirmed |
| C-002 | M. B. Lundeberg et al. | full_text | corrected |
| C-003 | G. X. Ni et al. | abstract | confirmed |
| C-004 | G. Kipp et al. | full_text | confirmed |
| C-005 | H. Graef et al. | full_text | confirmed |
| C-006 | J. C. Swihart | abstract | confirmed |
| C-007 | M. Hofheinz et al. | full_text | confirmed |
| C-008 | J. Griesmar et al. | full_text | confirmed |
| C-009 | A. Frisk Kockum et al. | full_text | confirmed |
| C-010 | L. Bretheau et al. ([31], erratum exists) | metadata | unverified |
| C-011 | A. Peugeot et al. ([33]) | metadata | unverified |
| C-012 | A. M. Potts et al. 2023 ([42]) | metadata | unverified |
| C-013 | P. Alonso-González et al. ([45]) | metadata | unverified |
| C-014 | A. M. Potts et al. 2026 ([43]) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Information was not available (not in the arXiv record; authors not asked, run automated).
- The line cuts described were reconstructed by this review from the colour scale of the Fig. 4b raster; they are not in the paper, depend on that decoding and on the background chosen, and are indicative only.
- C-010 to C-014 were checked as records only; no finding rests on them.
- Device width and thickness used in estimates are assumptions.
- The lifetime in C-005 and the mean-free-path conversion for C-004 are this review's calculations.
- Most background references were not checked; some lookups failed with rate limits.
- Ni et al. and Swihart were read only as abstracts.
- Searches for prior work were limited and cannot establish priority.
