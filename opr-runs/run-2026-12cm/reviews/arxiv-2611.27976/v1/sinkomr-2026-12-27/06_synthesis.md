# Review of "Observation of rotonic density enhancement at the boundary of a uniform dipolar superfluid"

| | |
|---|---|
| Paper | arXiv:2611.27976v1 |
| Notices on the paper | none found (arXiv abstract page, checked 2026-12-27) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a dipolar erbium condensate in a disc-shaped box trap, a density peak next to the wall that grows with dipolar strength, a finite-wavevector peak in bulk density fluctuations, and a modulation of the edge at strong dipolar interaction, compared with an annular trap and Gross–Pitaevskii (GP) simulations. The observations of the edge peak, its growth and the edge modulation are well supported. Three headline statements hold only in narrower form. The peak is shown to be a dipolar edge enhancement, not yet the predicted rotonic oscillation as opposed to ordinary long-range edge build-up. At weak dipolar strength the measured structure factor is several times this review's equilibrium estimate at the quoted temperature, for reasons not identified. As a result, the fluctuation–dissipation link between bulk and edge is a shared trend with a partial reconstruction, not a quantitative test.

**In plain language.** The researchers held a magnetic atomic gas in a flat-bottomed "box" made of light and saw atoms pile up just inside the wall, more so when the magnetic forces were stronger. At the strongest settings the pile broke into lumps. These observations look solid. Whether the pile-up is the long-sought "roton" ripple, and whether the random density noise in the middle explains it, is less certain.

## 2. What the paper establishes

- A condensate in a trap flat to a few per cent away from its edge (A-01, A-03).
- A density peak at the wall already at ε_dd = 0.6, whose excess roughly doubles with ε_dd and with η_dd (C-01, C-02, C-04).
- A finite-k peak in the bulk structure factor that grows with ε_dd and lies above the non-dipolar curve (D-01, D-03).
- A modulation of the boundary above ε_dd ≈ 1.6 with random phase, growing similarly in an annulus (E-01, E-03, E-05), and in GP a matching instability (E-06).
- The single-mode spectrum and the recoil estimates are correct (A-05, B-01).

Done well: 100-shot ensembles for profiles and spectra; a measured flatness bound; a stated exclusion rule; an annulus as a companion geometry; real-time and ground-state simulations side by side.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The edge peak is not separated from non-rotonic dipolar edge build-up (C-06)

One overshoot and a shallow dip are measured, not the repeated oscillation of period 2π/k_r that the cited prediction describes. The dip, which a monotonic 1/x tail cannot produce, is about one error bar deep and absent from GP. The peak is present (1.28) at ε_dd = 0.6, where the single-mode spectrum has no roton minimum. Long-range side-by-side repulsion alone makes a dipolar gas accumulate at a sharp wall [C-001], and the paper's own 1/x tail has that origin. A static response peaked at finite k also exists here, so "rotonic" may well be right; no measurement or calculation in the paper isolates it. Resolution: compare GP with and without the momentum-dependent softening, show the period following 2πℓ_z as ω_z changes, or resolve a second maximum near the instability.

#### I-2: The bulk fluctuations are much larger than equilibrium estimates (D-02, D-04, D-05)

With T = 44 nK, the paper's Eqs. (1)–(2) give S ≤ 1.5 at ε_dd = 0.6; the data reach 8.6. The compressibility limit at low k is about 0.6–2; the ε_dd = 0.6 data at kℓ_z ≈ 0.3–0.5 are 5–9. At kℓ_z = 5 the data are about twice the non-dipolar curve. (Calculations by this review. The single-mode form understates softening at high ε_dd [C-006], so the argument rests on the weakly dipolar data.) No photon-shot-noise subtraction or measured imaging response is described, which in-situ fluctuation work normally needs [C-007], and no test of equilibrium after the 50 ms ramp. The growth with ε_dd survives, and thermal occupation would outweigh zero-point fluctuations at 44 nK (D-05). Not established are the size of the rotonic effect, that the signal is equilibrium thermal fluctuation, and the gap to the non-dipolar line as a measure of softening.

#### I-3: The fluctuation–dissipation link is a trend, not a test (D-11)

The linear-response construction recovers 30–40% of the edge excess with a broader peak. It imposes n(0) = 0, and its integrals depend on an unstated cut-off because the measured S(k) does not fall to zero. Fig. 3c correlates two quantities that both rise with ε_dd. With I-2, the input is not shown to be the equilibrium response. The paper itself says linear response is not quantitative at a wall (p. 2) and reports the underestimate (p. 4); the finding concerns the input and the cut-off.

## 4. Minor and cosmetic points

- The GP agreement weakens with ε_dd: at 1.47 the predicted peak is 1.76 against 1.56 measured (excess about 35% high), profiles are broader and the dip is missing; no theory uncertainty or resolution convolution is given (C-05).
- Wall width at the atoms is not measured; a 2.8 µm focal offset is mentioned (A-02).
- No uncertainty on the atom number; transfer to high-intensity images not described (A-04).
- P = n0μ/2 and the far-field coefficient are single-mode results used at μ of several ℏω_z; Eq. (7) has integration limits that diverge as printed (B-02, B-03).
- Regge 1972 could not be opened (B-04).
- μ varies by a factor of two across the η_dd sweep, not "modest"; the µx² onset is below the resolution (C-03).
- T = 44(5) nK depends on the fit window and computed MTF; data above kℓ_z ≈ 3.5 depart from the fit (D-06).
- The wavevector behind the Δ values is not stated; the peak positions do not reproduce them, and they are several times below Eq. (1) (D-07, D-08).
- Equality S = k_BTχ assumes equilibrium (D-09); the linear-response profiles match only roughly (D-10).
- The modulation period is not quantified (E-02); the simulated onset is shifted and much sharper (E-04); thermal broadening of the onset is asserted (E-07).
- n0 and x = 0 are not defined, and the flat 0.19 n0 at x < 0 is not explained (C-01, C-05).

## 6. References

All 58 references with identifiers have matching records and no reported notices. Of the deep-dives, [13], [38], [44], [46] support their use; [16], [45], [48] in part; [9] could not be accessed. All sources read were read as arXiv versions.

## 7. Methods

Sound: ensemble sizes, flatness check, exclusion rule, recoil estimates, matched annulus protocol, ground-state versus real-time comparison. Gaps: imaging response and noise, wall profile, n0 and position zero, fit windows and cut-offs, noise floor of the contrast measure, simulation sensitivity, data and code on request only.

## 8. What would settle the open questions

1. Calibrate imaging noise and response on thermal clouds and repeat S(k); vary the hold time (I-2, I-3). Part of the smallest decisive set.
2. GP with and without finite-k softening, convolved with the measured resolution and wall (I-1; C-05). Part of the smallest decisive set.
3. Edge profiles at several ω_z to test the 2πℓ_z scaling of peak position or a second maximum (I-1).
4. State cut-offs, the Δ wavevector, n0 and x = 0.
5. Azimuthal power spectra of the edge (E-02).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: dipolar superfluid in a homogeneous trap | established |
| C-01: edge enhancement even at low ε_dd | established |
| C-04: growth with ε_dd and η_dd | established |
| C-06: rotonic density enhancement confirmed | established in part |
| D-02: rotonic bulk fluctuations | established in part |
| D-11: link through the fluctuation–dissipation theorem | established in part |
| E-01: azimuthal modulation of the boundary | established |
| E-05: analogy with a quasi-1D annulus | established |
| F-01: not observed before | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dipolar condensate in a box | 2 | Supported |  | Medium |
| A-02 | Sharpness of the walls | 1 | Partially Supported | Minor | Medium |
| A-03 | Flatness of the trap | 1 | Supported |  | High |
| A-04 | Atom-number calibration | 1 | Partially Supported | Minor | Medium |
| A-05 | Atomic motion during imaging | 1 | Supported |  | High |
| B-01 | Single-mode dipolar spectrum | 1 | Supported |  | High |
| B-02 | Quadratic edge law | 2 | Partially Supported | Minor | High |
| B-03 | Far-field 1/x tail | 2 | Partially Supported | Minor | Medium |
| B-04 | Regge's boundary oscillations | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Edge peak at the lowest ε_dd | 2 | Supported |  | High |
| C-02 | Common initial rise | 1 | Supported |  | High |
| C-03 | Test of the quadratic law | 2 | Unsupported | Minor | High |
| C-04 | Growth with ε_dd and η_dd | 2 | Supported |  | High |
| C-05 | Agreement with Gross–Pitaevskii | 2 | Partially Supported | Minor | High |
| C-06 | Attribution of the peak to rotons | 3 | Partially Supported | Major | Medium |
| D-01 | Peak in S(k) | 2 | Supported |  | Medium |
| D-02 | Bulk fluctuations called rotonic | 2 | Partially Supported | Major | Medium |
| D-03 | Data above the non-dipolar curve | 1 | Supported |  | High |
| D-04 | Excess attributed to roton softening | 2 | Partially Supported | Major | Medium |
| D-05 | Fluctuations said to be thermal | 2 | Partially Supported | Major | Medium |
| D-06 | Temperature from high-k fluctuations | 2 | Partially Supported | Minor | Medium |
| D-07 | How Δ is extracted | 2 | Partially Supported | Minor | Medium |
| D-08 | Linear Δ² versus 1/ε_dd | 2 | Partially Supported | Minor | Medium |
| D-09 | Range of the classical FDT | 2 | Partially Supported | Minor | Medium |
| D-10 | Linear-response profiles | 2 | Partially Supported | Minor | Medium |
| D-11 | Bulk–edge link through FDT | 2 | Partially Supported | Major | Medium |
| E-01 | Azimuthal modulation of the edge | 2 | Supported |  | High |
| E-02 | Modulation period | 2 | Partially Supported | Minor | Medium |
| E-03 | Random modulation phase | 1 | Supported |  | High |
| E-04 | Simulation against experiment | 2 | Partially Supported | Minor | High |
| E-05 | Analogy with the annulus | 2 | Supported |  | Medium |
| E-06 | Dynamical instability in the simulation | 2 | Supported |  | Medium |
| E-07 | Why the measured onset is gradual | 2 | Unsupported | Minor | Medium |
| F-01 | No earlier observation | 2 | Supported |  | Low |
| F-02 | Earlier dipolar experiments used harmonic traps | 1 | Supported |  | Medium |
| F-03 | Outlook for the annulus | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Juhász, M. Krstajić, D. Strachan, E. Gandar, R. P. Smith, How to realize a homogeneous dipolar Bose gas in the roton regime, Phys. Rev. A 105, L061301 (2022) | full_text | confirmed |
| C-002 | S. M. Roccuzzo, S. Stringari, A. Recati, Supersolid edge and bulk phases of a dipolar quantum gas in a box, Phys. Rev. Research 4, 013086 (2022) | full_text | confirmed |
| C-003 | H.-Y. Lu, H. Lu, J.-N. Zhang, R.-Z. Qiu, H. Pu, S. Yi, Spatial density oscillations in trapped dipolar condensates, Phys. Rev. A 82, 023622 (2010) | full_text | confirmed |
| C-004 | R. M. Wilson, S. Ronen, J. L. Bohn, H. Pu, Manifestations of the roton mode in dipolar Bose-Einstein condensates, Phys. Rev. Lett. 100, 245302 (2008) | full_text | confirmed |
| C-005 | R. N. Bisset, P. B. Blakie, S. Stringari, Static-response theory and the roton-maxon spectrum of a flattened dipolar Bose-Einstein condensate, Phys. Rev. A 100, 013620 (2019) | full_text | confirmed |
| C-006 | D. Baillie, P. B. Blakie, A general theory of flattened dipolar condensates, New J. Phys. 17, 033028 (2015) | full_text | confirmed |
| C-007 | C.-L. Hung, X. Zhang, L.-C. Ha, S.-K. Tung, N. Gemelke, C. Chin, Extracting density-density correlations from in situ images of atomic quantum gases, New J. Phys. 13, 075019 (2011) | full_text | confirmed |
| C-008 | J. Hertkorn et al., Density fluctuations across the superfluid-supersolid phase transition in a dipolar quantum gas, Phys. Rev. X 11, 011037 (2021) | full_text | confirmed |
| C-009 | T. Regge, Free boundary of He II and Feynman wave functions, J. Low Temp. Phys. 9, 123 (1972) | metadata | unverified |
| C-010 | M. Krstajić, J. Kučera, L. R. Hofer, G. Lamb, P. Juhász, R. P. Smith, Interaction shift of the Bose-Einstein condensation temperature in a dipolar gas, Phys. Rev. A 111, L051303 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Regge 1972 [9] not opened; Rasetti and Regge [10] and Dalfovo [11] not opened.
- All opened outside sources were arXiv versions, read in the parts relevant to the claims.
- Raw data and code were not available. Plot values were read from rendered figures; the modulation-period estimate uses colour-mapped images from the PDF.
- Equilibrium S(k) estimates use single-mode and Thomas–Fermi limits, not a 3D Bogoliubov calculation.
- The novelty search was limited.
- No person has checked this review.
