# Review of "Hybridization-Induced Enhancement of the Thermoelectric Response in the Kagome Material CsCr6Sb6"

| | |
|---|---|
| Paper | arXiv:2610.29366, v1 |
| Notices on the paper | none found on the arXiv listing; the listing gives a journal reference (Chinese Physics Letters 43, 110704), not compared |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Seebeck, Nernst, thermal-conductivity, specific-heat and Hall data on CsCr6Sb6. The measured signals are clear: a Seebeck minimum of about -51 uV/K near 29 K, a 9 T Nernst maximum of 4.4 uV/K near 17 K, both growing steeply below about 70 K, and a 30–80 K Nernst coefficient that the heavy-fermion scaling form describes. The main problem is internal: the plotted mobility and electronic thermal conductivity do not follow from the plotted resistivity, by factors of 2.3–4.4. The mobility feeds the semiclassical Nernst analysis, so the quoted mobility and the plotted estimate need revision; the qualitative statements built on them survive. The attribution of the enhancement to hybridization rests on temperature coincidence with other groups' measurements, with no control.

**In plain language.** The material produces a sizeable voltage from a temperature difference when cold, and that part is measured convincingly. One of the derived numbers, how easily electrons move, does not agree with the paper's own raw curves. The explanation offered for the large signal is reasonable but not yet tested against other explanations.

## 2. What the paper establishes

- Negative Seebeck and Hall signals, an apparent carrier density falling from 1.2e22 to 1.3e20 cm^-3, and linear Nernst field sweeps (A-06, A-07, A-08, B-01, D-01).
- Steep growth of both thermoelectric signals below about 70 K, near the coherence and short-range-order temperatures reported elsewhere (B-02, B-03).
- A bare-mass single-band estimate cannot give the low-temperature thermopower, while a mass of 60 m0 overshoots it (B-05, B-07).
- A low-temperature Nernst magnitude consistent with a small Fermi energy and a mobility that rises on cooling (D-05).
- A Hamann-type fit that reproduces rho(T) below 70 K (A-03, A-04, A-05).
- Specific-heat parameters and a small anomaly near 70 K; phonon-dominated, peak-free thermal conductivity (C-01, C-02, C-04, C-06).
- The 30–80 K Nernst coefficient is described by the scaling form, with an onset near 80–85 K (D-06, D-07, D-08).
- Phonon drag is kinematically possible and is correctly left unquantified (B-08, B-09). The transverse signals were antisymmetrized and the thermal-conductivity errors are stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Mobility does not follow from the plotted resistivity (A-10)

With n from Fig. 1(e) and rho from Fig. 1(c), mu = 1/(n e rho) [C-009] is 24 cm^2/Vs at 2 K (Fig. 1(f): 56), 17 at 20 K (50) and 4 at 100 K (14). The electronic thermal conductivity in Fig. 2(c) is high by the same temperature-dependent factors (C-03), so two derived curves point to a second resistivity curve that is not shown; which is in error cannot be told. Effects: "mobility reaching about 50" is contradicted; the semiclassical Nernst curve drops 2.3–4 times and then lies below the data up to 30 K and above it from 50 K (D-03, D-04). The comparison with CsV6Sb6 and the reading of D-05 survive. Resolution: publish rho and R_H for the specimen(s) used and redo Figs. 1(f), 2(c), 2(d) and 3(b,c).

#### I-2: Hybridization as the cause is not isolated (E-01, E-02)

The enhancement over a bare band is shown. Its cause is inferred mainly from onsets coinciding with ARPES and muSR results on other specimens [C-002] [C-003]. The specific-heat anomaly near 70 K in these specimens fixes a temperature scale but not its origin. Multiband compensation, phonon drag and magnetic scattering are not excluded. The other published crystals have about ten times fewer carriers [C-001] [C-002], so transferring their scales is not automatic. The body hedges ("most likely"); the title and abstract do not. Resolution: a control that changes hybridization, and thickness or disorder variation to size phonon drag.

## 4. Minor and cosmetic points

- D-02: the 18–37 K drag window and the steep onset make phonon drag an unlikely sole cause of the 30–80 K Nernst signal, but no measurement separates it.
- D-04: the plotted semiclassical curve uses the mobility of I-1; with the corrected one the order of magnitude still holds up to about 50 K.
- C-03: kappa_el is 3.2–3.6 times the Wiedemann-Franz value from Fig. 1(c).
- B-06: the plotted S_N0 corresponds to r = -1/2, not the stated r = 0.
- C-05: l_ph is 2.3 times the stated formula; the inset's unit label does not fit its numbers.
- B-04: the extrema are near 29 K (Seebeck) and 17 K (Nernst), not 20–25 K.
- B-12: CeRu4Sn6 shows little 9 T effect on S except below about 6 K [C-006]; the CeCu2Si2 field statement is about the Nernst coefficient, not S [C-007].
- B-10, B-11: a weak 9 T response is not evidence for drag, and 9 T is comparable to kB TK.
- A-02: no 70 K kink is visible in Fig. 1(c); the resistivity has a broad minimum near 80 K.
- A-09, C-06: the differences from Ref. 26 in carrier density, gamma and the specific-heat anomaly are not discussed [C-001].
- C-07: one of the two examples does not show a lambda-like anomaly [C-011] [C-012].
- D-03: the Fig. 3(c) point uses the higher mobility and a temperature not far below E_F/kB.
- No data availability statement, sample count or uncertainties on fitted values.

## 6. References

All 68 identifiers were looked up; no retraction was found (refs. 9 and 44 carry corrections). Refs. 28, 29, 56 and 42 support their use. Refs. 26, 30, 43 and 67 support it in part. Ref. 68 supports it. On the field-independence statement, ref. 54 supports it in part and ref. 55 does not support it. Ref. 27 could not be judged from its abstract. Other references were checked as records only.

## 7. Methods

Sound: antisymmetrized transverse signals, stated thermal-conductivity errors, a reproducible Hamann fit, and estimates labelled as limiting ones. Gaps: derived transport quantities inconsistent with the resistivity; no specimen identification; no control for attribution; a mislabelled scattering exponent; a mean free path that does not recompute; no data statement.

## 8. What would settle the open questions

1. (Resolves I-1.) Numerical rho(T), R_H(T) and specimen labels; corrected Figs. 1(f), 2(c,d), 3(b,c).
2. Thermopower and Nernst on a second crystal with its own rho and R_H.
3. Thickness or disorder dependence to size phonon drag (I-2, D-02).
4. Pressure or substitution tuning, or an analogue without hybridization (I-2).
5. Two-band analysis of Hall and thermoelectric data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: hybridization-induced enhancement | established in part |
| B-02: rapid increase below TF | established |
| D-06: universal scaling at 30–80 K | established |
| D-08: consistent with renormalized quasiparticles | established |
| B-09: phonon drag and quasiparticles may both contribute | established |
| D-05: low-temperature magnitude, small E_F, enhanced mobility | established (the plotted mobility values are not, see A-10) |
| E-02: platform for flat-band Kondo physics | established in part |

## Appendix A: Verdict for every claim

Counts: 23 Supported, 12 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | gap and flat bands from Ref. 26 | 1 | Supported | none | High |
| A-02 | resistivity upturn and kink at 70 K | 1 | Partially Supported | Minor | High |
| A-03 | log-T regime and saturation | 1 | Supported | none | Medium |
| A-04 | Hamann fit | 2 | Supported | none | High |
| A-05 | T-squared form as Nagaoka behaviour | 2 | Supported | none | Medium |
| A-06 | Hall sign | 1 | Supported | none | High |
| A-07 | carrier density falls on cooling | 1 | Supported | none | High |
| A-08 | lower carrier density than CsV6Sb6 | 2 | Supported | none | High |
| A-09 | effective mass from specific heat | 2 | Partially Supported | Minor | High |
| A-10 | mobility values | 2 | Contradicted | Major | High |
| B-01 | Seebeck sign and temperature trend | 1 | Supported | none | High |
| B-02 | rapid increase below TF | 2 | Supported | none | High |
| B-03 | coincidence with magnetic correlations and resonance | 2 | Supported | none | High |
| B-04 | location of the extrema | 1 | Partially Supported | Minor | High |
| B-05 | bare-band thermopower cannot account | 2 | Supported | none | High |
| B-06 | S_N0 calculated with r = 0 | 1 | Contradicted | Minor | High |
| B-07 | renormalized-mass diffusion estimate | 2 | Supported | none | High |
| B-08 | phonon-drag window | 1 | Supported | none | High |
| B-09 | phonon drag may contribute | 1 | Supported | none | Medium |
| B-10 | weak field response as a sign of phonon drag | 2 | Unsupported | Minor | Medium |
| B-11 | 9 T too small to perturb the state | 2 | Partially Supported | Minor | Medium |
| B-12 | weak field response in other Kondo systems | 1 | Partially Supported | Minor | High |
| C-01 | specific-heat parameters | 2 | Supported | none | Medium |
| C-02 | thermal conductivity is mostly phononic | 1 | Supported | none | High |
| C-03 | electronic term from Wiedemann-Franz | 1 | Contradicted | Minor | High |
| C-04 | glass-like phonon conductivity | 2 | Supported | none | High |
| C-05 | phonon mean free path | 2 | Partially Supported | Minor | High |
| C-06 | lambda-like anomaly | 2 | Supported | none | Medium |
| C-07 | anomaly as short-range order | 1 | Partially Supported | Minor | Medium |
| D-01 | Nernst field and temperature dependence | 1 | Supported | none | High |
| D-02 | phonon drag not dominant in the Nernst signal | 2 | Partially Supported | Minor | Medium |
| D-03 | point near the semiclassical line | 2 | Partially Supported | Minor | High |
| D-04 | semiclassical estimate of the Nernst signal | 2 | Partially Supported | Minor | High |
| D-05 | low-temperature magnitude and renormalized quasiparticles | 2 | Supported | none | Medium |
| D-06 | universal scaling form at 30-80 K | 2 | Supported | none | Medium |
| D-07 | onset temperature close to ARPES crossover | 2 | Supported | none | Medium |
| D-08 | scaling and renormalized quasiparticles | 2 | Supported | none | Medium |
| E-01 | hybridization-induced enhancement | 2 | Partially Supported | Major | Medium |
| E-02 | platform for flat-band Kondo physics | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B. Song et al., doi:10.1038/s41467-025-60785-3 | full_text | confirmed |
| C-002 | X. Liu et al., doi:10.1103/f8b9-q54m | full_text | confirmed |
| C-003 | R. Zhang et al., doi:10.1038/s41467-026-70779-4 | full_text | confirmed |
| C-004 | G. Yang et al., doi:10.1103/618x-hmhg | abstract | confirmed |
| C-005 | Y.-f. Yang, doi:10.1103/PhysRevResearch.2.033105 | full_text | confirmed |
| C-006 | E. M. Brüning et al., doi:10.1103/PhysRevB.82.125115 | full_text | corrected |
| C-007 | P. Sun and F. Steglich, doi:10.1103/PhysRevLett.110.216408 | full_text | confirmed |
| C-008 | K. Behnia, doi:10.1088/0953-8984/21/11/113101 | full_text | confirmed |
| C-009 | Q. Yin et al., doi:10.1088/0256-307X/38/12/127401 | full_text | confirmed |
| C-010 | M. Shi et al., doi:10.1038/s41467-022-30442-0 | full_text | confirmed |
| C-011 | H. S. Nair et al., doi:10.1103/PhysRevB.97.134409 | abstract | confirmed |
| C-012 | J. A. Hodges et al., doi:10.1103/PhysRevLett.88.077204 | abstract | confirmed |

## Appendix C: Limits of this review

- The journal version (Chinese Physics Letters) was not compared.
- Refs. 27, 67 and 68 were read as abstracts only; refs. 28, 29, 30, 42, 43, 54, 55 and 56 as arXiv versions.
- Figure values come from vector coordinates; no raw data are available.
- Refs. 31-41, 44-53 and 57-66 were not read for content.
- The conversion behind the discrepancy in I-1 cannot be traced without the data.
