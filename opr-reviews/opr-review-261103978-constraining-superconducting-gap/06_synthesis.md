# Review of "Constraining the Superconducting Gap of Monolayer FeSe/SrTiO3 via Statistical Analysis and Tip-Height-Dependent Tunneling Spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.03978, v1 (2 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses 0.3 K tunnelling spectroscopy at varying tip height on monolayer FeSe/SrTiO3 to separate Andreev reflection from ordinary quasiparticle tunnelling. It concludes that the superconducting gap lies between 6 and 13 meV. What holds: deep inside the hard gap (|V| ≲ 2.5 mV) the normalized decay rate is about 2, a clear Andreev signature (C-04). Low-energy conductance is confined to defects, and the gap is fully open at the measured location (D-01, E-02, C-07). What does not hold as written: the spectra show quasiparticle-like conductance from about 4.5 meV, below the stated 6 meV lower bound (C-05, C-07). The κ/κN excess that defines the 6–13 meV "mixed" region is at most about 15%, the same size as the unexplained variation above 13 meV (C-08). And a decay rate near 1 cannot rule out a larger gap on part of the Fermi surface (E-03). The most important reason is that the junction reaches 0.25–0.35 G0. The method's own source papers show that in this regime κ/κN departs from the simple 1/2 scale in the way Fig. 2(b) does (C-06).

**In plain language.** The authors bring the microscope tip closer and closer to a one-atom-thick superconductor and watch how fast the current grows. Andreev reflection, a current carried in pairs, should grow twice as fast as ordinary current. They see that clearly at the lowest energies, which confirms a fully open superconducting gap. But the energies they quote as the gap's lower and upper limits are not pinned down as firmly as the abstract says: the lower limit looks closer to 4.5 meV than 6 meV, and the data cannot exclude a gap larger than 13 meV on part of the material's electronic structure.

## 2. What the paper establishes

- A reproducible 0.3 K spectrum of ML FeSe/STO with fine structure near ±5, ±6, ±7 and ±13 mV that is not resolved at 4.2 K (B-02), with the 4.2 K spectrum matching earlier reports (B-01, A-02, A-03).
- A fully open gap at the measured location: zero conductance to within the line width for |V| ≲ 4 mV (C-07, narrower form).
- κ/κN ≈ 2.1–2.25 deep inside the gap and ≈1 at high bias, the signature of a crossover from quasiparticle tunnelling to Andreev reflection that the method's earlier work established on Pb (C-02, C-03, C-04).
- Conductance below a few meV that is confined to defects, with extended conductance at and above 6 mV (D-01, D-02, E-02).
- A measured anticorrelation between low-bias and 6–20 meV conductance maps and positive correlation within the gap-edge range (D-04, D-06).
- Methods done well: unprocessed tip-height spectra (Fig. 2a) shown beside the derived κ/κN (Fig. 2b); temperature and modulation given and small compared with the features; a growth recipe given in detail; and the paper's stated aim of avoiding peak-to-gap assignments, which it keeps to (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**The lower bound of 6 meV is above where quasiparticle states set in (C-05, C-07, D-03, E-03).** Fig. 1(b) at 0.3 K shows zero conductance only for |V| ≲ 4 mV and a peak at ±4.5–5 mV. That peak carries about 15–25% of the normal-state conductance, and by +6 mV the conductance is about 45% of it. The same peaks appear in Fig. 2(a), and κ/κN dips to about 1.05–1.1 near ±4.5 mV in Fig. 2(b). The maps jump from ±3.5 to ±6 mV with nothing between. In weak tunnelling a fully gapped superconductor shows zero conductance only below Δmin [C-004], so the data point to Δmin ≈ 4–5 meV at this location. The paper also does not reconcile its bound with the ARPES minimum of about 8 meV [C-005]. Would resolve it: a stated onset criterion with an uncertainty, applied at several defect-free locations, and maps between 3.5 and 6 mV.

**The decay-rate regions are read in the weak-transmission limit, but the data reach near contact (C-06, E-01).** Fig. 2(a) reaches about 19–27 µS, which is 0.25–0.35 G0. Fig. 2(b) shows κ/κN above 2 (up to about 2.45) near zero bias and non-monotonic structure (1.7, then about 1.05) between 3 and 5 mV, rather than the "nearly constant κ/κN ≈ 2" the text describes. Ref. [30], which the paper cites for κA/κN = 2, reports that near contact κ/κ0 rises to 2.7 mid-gap and falls below 1 at gap edges [C-002]. Ref. [31] places the onset of higher-order processes at about 0.1 G0 [C-003]. The fitting interval and G/G0 are not stated. Would resolve it: κ/κN for fit windows restricted by G/G0, with uncertainties.

**Region II ("mixed", 6–13 meV) is not distinguished from the normal-state variation (C-08, C-09, E-01).** In Region II κ/κN is about 1.05–1.15 on the negative side. On the positive side it falls to 1.0 near +10 mV and about 0.9 by +14 mV. Region III, taken as pure quasiparticle tunnelling, spans about 0.85–1.0, a spread of the same size. No uncertainty is given, and the boundary is drawn at ±14 mV while the text says ±13. Ref. [29] shows that κ/κN inside a gap can lie anywhere from about 0 to 3 [C-001], so a value near 1 does not by itself mark quasiparticle tunnelling. Would resolve it: uncertainties on κ/κN from several locations, and the same measurement above Tc.

**The upper bound of 13 meV is not a bound on the largest gap (E-03, C-09).** κ/κN ≈ 1 above 13 meV shows that quasiparticle current dominates there. In a multiband or anisotropic superconductor this happens once the smallest-gap regions contribute quasiparticle current, whatever the largest gap. The paper's 13 meV agrees with the ARPES maximum [C-005], but it excludes the 15–17.5 meV peaks reported by STM [C-006, C-007] without an argument. Would resolve it: a model calculation of κ/κN for candidate gap structures compared with Fig. 2(b).

**The anticorrelation of maps has an untested set-point explanation (D-05, D-07).** The mapped region was imaged at 25 mV, 5 nA, and the grid mode is not stated. With per-pixel stabilization the integrated conductance to the setpoint bias is fixed at every pixel [C-009]. Extra defect conductance below 6 mV then lowers the measured conductance at higher biases, which gives the observed sign of correlation without any intrinsic redistribution. Would resolve it: the same analysis on a constant-height grid or a grid stabilized well outside ±25 mV.

**Robustness is asserted from missing figures (C-10).** The statement that the scales recur at other locations and fit intervals rests entirely on Figs. S7 and S8, which were not supplied, and the number of locations is not given.

**The significance claim outruns the demonstration (E-05).** "Establish ... as a powerful approach" rests on one film and one κ/κN curve, with the qualifications above.

## 4. Minor and cosmetic points

- A-01: bulk FeSe Tc is given as ~6 K, but ref. [2] reports 8 K [C-008]; 60/8 = 7.5, so "more than an order of magnitude" does not follow, and the abstract says "nearly ten times".
- C-02: the Fig. 2(b) caption puts the boundaries at ±13 mV; the dashed lines are at about ±14 mV.
- B-03, B-04, B-05, B-06: the temperature evolution, electron temperature and noise floor are only in the missing Figs. S3–S5; the fitted electron temperature is not stated in the text.
- A-05: crystalline quality and coverage are only in Figs. S1, S2.
- The setpoints for Fig. 1(b), for z = 0 in Fig. 2 and for the Fig. 3 grid are not given; the decapping anneal is not specified; the grid size and pixel count of Fig. 3 are not given; the gray band in Fig. 2(b) is not defined.
- D-04: the anticorrelated region extends to about 20 mV, beyond the 13 mV line drawn in Fig. 3(d).
- No data or code availability statement.

## 6. References

All 44 reference records match their DOIs. Ref. [38] carries a correction notice; no claim leans on it. Deep-dives:

- [29] Ko et al. 2021: supports in part. It supports κ > κN as an Andreev signature, but also shows κ/κN from about 0 to 3 inside a gap [C-001].
- [30] Ko et al. 2022: supports κA/κN = 2 in the tunnelling limit, and documents near-contact behaviour like that in Fig. 2(b), which the paper does not discuss [C-002].
- [31] Maksymovych et al. 2026: supports in part. Mixed currents give intermediate κ/κN, but their weights depend on coupling (above 0.1 G0 here) and pairing symmetry [C-003].
- [37] Sukhachov et al. 2023: supports the weak-transmission scaling; its onset criterion places Δmin near 4–4.5 meV in these data [C-004].
- [26] Zhang et al. 2016: supports the 8–13 meV ARPES range [C-005].
- Uncited: Macdonald et al. 2016, the set-point effect on conductance grids [C-009].

Read as comparisons: [20] [C-006], [22] [C-007], [2] [C-008], and [32] at abstract level [C-011]. Not opened beyond the record: [28] [C-010], [34]/[35] [C-012], [36].

## 7. Methods

- Decay-rate spectroscopy (Topic 1): meaningful and well motivated. Gap: the junction regime (G/G0), the fit interval and the uncertainties are missing.
- Spectral resolution and temperature (Topic 2): sound design; the calibration results are in the missing supplement.
- Gap-bound extraction (Topic 3): no criterion or uncertainty; the spectra place the onset below 6 meV.
- Maps and correlation (Topic 4): the set point and grid mode are not stated; the set-point alternative is untested.
- Samples (Topic 5): the growth recipe is given; the characterization is in missing Figs. S1, S2.
- Replication (Topic 6): one curve and one field of view are shown; the number of locations is unstated.
- Consistency and availability (Topic 7): there are two small inconsistencies; the supplement is absent and there is no data statement.

## 8. What would settle the open questions

1. κ/κN versus bias for fit windows binned by junction conductance in units of G0, with uncertainties, at several defect-free locations (settles C-06, C-08, E-01).
2. A stated onset criterion with uncertainty applied to the 0.3 K spectra, plus maps between 3.5 and 6 mV (settles C-05, C-07, D-03).
3. The same tip-height analysis above Tc or on Au(111) with the same tip, to fix the normal-state spread of κ/κN (settles C-08).
4. A κ/κN calculation for candidate multiband gap structures (for example with a 15–17 meV component) compared with Fig. 2(b) (settles E-03, C-09).
5. A constant-height grid, or a grid stabilized well outside ±25 mV, analysed with the same correlation method (settles D-05, D-07).
6. The Supporting Information (Figs. S1–S8) (settles A-05, B-03 to B-05, C-10).

No finding is Critical, so no smallest set for Critical findings is needed.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: three regimes (Andreev <6 meV, mixed 6–13 meV, quasiparticle >13 meV) | established in part |
| E-02: conductance defect-localized below 6 meV, extended above | established |
| E-03: gap constrained to 6–13 meV | established in part |
| C-07: fully open gap with minimum of order 6 meV | established in part |
| D-05: anticorrelation reflects defect-induced redistribution of spectral weight | established in part |
| E-05: statistical analysis established as a powerful approach | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc > 60 K, over ten times bulk (~6 K) | 1 | Partially Supported | Minor | High |
| A-02 | ARPES gaps 8–13 meV | 1 | Supported | none | High |
| A-03 | STM gaps 9–17 meV | 1 | Supported | none | Medium |
| A-04 | MBE growth on Nb:STO | 1 | Supported | none | High |
| A-05 | Crystalline quality, doping (S1, S2) | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Se square lattice | 1 | Supported | none | High |
| B-01 | 4.2 K peaks at ±9, ±16 mV | 1 | Supported | none | High |
| B-02 | Extra 0.3 K features | 2 | Supported | none | High |
| B-03 | Thermal broadening reproduces T dependence | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | Electron temperature from Pb(111) | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Features above noise floor | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | Fine structure genuine, thermally smeared | 1 | Partially Supported | Minor | Medium |
| C-01 | Exponential z-dependence | 1 | Supported | none | Medium |
| C-02 | κ/κN ≈ 1 above 13, ≈ 2 below 6 meV | 2 | Supported | none | High |
| C-03 | κA/κN ≈ 2 at weak transmission | 1 | Supported | none | High |
| C-04 | Crossover to Andreev reflection | 2 | Supported | none | Medium |
| C-05 | Negligible QP DOS below 6 meV | 2 | Partially Supported | Major | Medium |
| C-06 | Nearly constant κ/κN ≈ 2, Andreev-dominated | 2 | Partially Supported | Major | Medium |
| C-07 | Fully open gap, minimum of order 6 meV | 2 | Partially Supported | Major | Medium |
| C-08 | Region II mixed contributions | 2 | Unsupported | Major | Medium |
| C-09 | 6–13 meV as gap-edge crossover | 2 | Partially Supported | Major | Medium |
| C-10 | Robust across locations and intervals | 2 | Cannot Evaluate | Major | Medium |
| D-01 | Low-bias weight at defects | 1 | Supported | none | High |
| D-02 | Extended conductance at higher bias | 1 | Supported | none | Medium |
| D-03 | 6 meV threshold from maps | 2 | Partially Supported | Minor | High |
| D-04 | Negative correlation <6 vs 6–13 meV | 2 | Supported | none | Medium |
| D-05 | Anticorrelation from in-gap-state redistribution | 2 | Partially Supported | Major | Medium |
| D-06 | Positive correlation within gap-edge region | 1 | Supported | none | Medium |
| D-07 | Correlations link in-gap states and gap edge | 2 | Unsupported | Minor | Medium |
| E-01 | Three energy regimes | 2 | Partially Supported | Major | Medium |
| E-02 | Defect-localized below 6 meV, extended above | 2 | Supported | none | Medium |
| E-03 | Gap between 6 and 13 meV | 2 | Partially Supported | Major | Medium |
| E-04 | Scales found without peak assignment | 1 | Supported | none | Medium |
| E-05 | Approach established as powerful | 2 | Partially Supported | Major | Medium |
| E-06 | Complementary route | 1 | Supported | none | Medium |

Counts: 17 Supported, 11 Partially Supported, 2 Unsupported, 0 Contradicted, 5 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ko, Dumitrescu, Maksymovych, PRR 3, 033248 (2021) [29] | full_text | confirmed |
| C-002 | Ko, Lado, Maksymovych, Nano Lett. 22, 4042 (2022) [30] | full_text | confirmed |
| C-003 | Maksymovych et al., Small (2026) e75379 [31] | full_text | confirmed |
| C-004 | Sukhachov, von Oppen, Glazman, PRL 130, 216002 (2023) [37] | full_text | confirmed |
| C-005 | Zhang et al., PRL 117, 117001 (2016) [26] | full_text | confirmed |
| C-006 | Fan et al., Nat. Phys. 11, 946 (2015) [20] | full_text | confirmed |
| C-007 | Zhang et al., Commun. Phys. 3, 75 (2020) [22] | full_text | confirmed |
| C-008 | Hsu et al., PNAS 105, 14262 (2008) [2] | full_text | confirmed |
| C-009 | Macdonald et al., Nanotechnology 27, 414004 (2016) (not cited by the paper) | full_text | confirmed |
| C-010 | Tanaka et al., PRB 98, 121410(R) (2018) [28] | metadata | unverified |
| C-011 | Ko et al., Nano Lett. 23, 8310 (2023) [32] | abstract | confirmed |
| C-012 | Tersoff and Hamann, PRL 50, 1998 (1983) [34] | metadata | unverified |

## Appendix C: Limits of this review

- The Supporting Information (Figs. S1–S8) was not supplied, and arXiv lists no ancillary files. Claims A-05, B-03, B-04, B-05 and C-10 are Cannot Evaluate for that reason, and B-06, C-01 and C-06 are judged only on the main text.
- Values read from Figs. 1(b), 2(a), 2(b) and 3(d) were read by eye from PDF renderings at 100–250 dpi. They carry a reading uncertainty of roughly ±0.05 in κ/κN, ±0.5 mV in bias and ±10% in conductance. No raw data were available.
- Two sources were not opened beyond their records: [28] (C-010, the third source for the 9–17 meV STM range) and [34] (C-012, cited for textbook exponential tunnelling). No negative verdict rests on either. Refs. [35] and [36] were checked only as records in Phase 1.
- Preprint versions (arXiv) were read for the published references C-001 to C-006 and C-008, C-009, C-011.
- The whole review, Phase 7 included, was done by a single agent, because no sub-agent tool was available. The verification therefore was not done in a fresh context.
