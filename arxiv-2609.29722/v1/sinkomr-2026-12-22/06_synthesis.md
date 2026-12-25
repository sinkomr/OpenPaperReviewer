# Review of "Cavity-waveguide coupling in phononic crystals"

| | |
|---|---|
| Paper | arXiv:2609.29722v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper simulates how localized modes of GaAs snowflake phononic-crystal cavities couple to a line-defect waveguide, proposes that the overlap of the isolated mode fields sets the coupling, and reports a resonance in a fabricated cavity near 398 MHz read out with a quantum dot. The mode survey, the anticrossing extraction and the observation of a sharp resonance at the cavity hold up. The overlap rule holds in a narrower form: the printed correlations (0.93, 0.99) reproduce, but only with three of 16 anticrossings excluded (0.11 with all), and the prefactor varies several-fold within each group. The experiment shows a resonance consistent with drive through the waveguide, but no measurement depends on the coupling, and the paper's own simulated coupling implies a waveguide loading far below the measured linewidth. One AAS point lies about 70 times off its plotted exponential fit.

**In plain language.** The authors study how a tiny vibrating cavity exchanges vibrations with a neighbouring channel. Their simulations suggest that the more the two vibration patterns overlap, the stronger the exchange, but this works as a rough guide, not a formula. In the laboratory they see the cavity ring at about the expected pitch. That does not yet show how strongly, or by which route, the channel feeds it.

## 2. What the paper establishes

- The localized and guided modes of the simulated structure, sorted by symmetry, with effective masses and group velocities (A-03, A-04).
- Anticrossing splittings for the L0 cavity spanning 0.042–7.7 MHz in an 11a supercell (B-01), with the AAS pair following the overlap ratio (B-02).
- Exchange of field profiles between two hybridizing AS waveguide branches (C-06), and the near-equal Bloch phases at small k (C-03).
- L1 spectra are too crowded for most two-level extractions, with one clean SSS crossing of 22 MHz (D-03, D-04).
- A clear resonance near 397.7 MHz in the line broadening of a quantum dot inside a fabricated L2 cavity, visible in the raw map (E-04). Reference points show no response on the crystal inside the gap and a response on the waveguide (E-07, E-09). Pulsed drive to limit heating and a local strain probe are sensible choices.
- Fewer guided modes or a larger separation give cleaner crossings (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The overlap scaling is weaker than stated (B-05, B-06, F-01)

Recomputing from Tables I and III reproduces r = 0.928 and 0.993 for 13 anticrossings. With the three ASA entries, r is 0.19 for the antisymmetric class and 0.11 overall. Within a class the ratio 2g/(η√m_eff) spans factors of 6.6 and 18; the ordering is nearly monotone, the proportionality is not. The √m_eff factor removes the amplitude normalization that first-order coupling theory keeps, η is a displacement rather than stress overlap, and only the L0 cavity at one separation is used. ASA is excluded as delocalized (B-04), but AAA and SSS, also described as broadly distributed, are kept. **Resolves it:** the elastic perturbation integral for all crossings, and a prediction tested on L1, L2 or another separation.

#### I-2: The experiment does not isolate cavity–waveguide coupling (E-10)

One device and one separation, with no quantity that changes with the coupling. From the paper's own simulated 2g = 0.209 MHz and the Fig. 9 slope, the golden-rule loading of the cavity by the guide is of order 1–2 kHz (Q of about 2 × 10^5), against a measured width near 640 kHz. Drive through the finite crystal barrier or membrane edges is not excluded. A related GaAs study used loaded Q against separation [C-002]. **Resolves it:** a separation series, or a device with the waveguide removed or interrupted.

#### I-3: The mode assignment is not demonstrated (E-11, E-12)

The simulated SSS mode is at 394.4 MHz, 0.8% (about five linewidths) below the measurement. That SSS is the only nearby cavity mode is asserted; no spectrum of the fabricated geometry is shown, the measured window is 390–405 MHz, and an L2 cavity can carry many modes [C-002]. No uncertainty is given on either frequency. **Resolves it:** the computed L2 mode list from measured dimensions and a mode-shape map or second matched resonance.

#### I-4: The distance-dependence fits do not describe all the data (D-01, D-02)

At M3 the AAS marker is near 1.5e-3 MHz while Table II gives 2.0e-5 MHz; ASA and AAA miss by factors of about 4 and 2.4. The amplitude A is the extrapolation to d = 0, so ln A = ln 2g(M1) + 1.299/λ identically, which largely produces the reported inverse tendency. A fit in ln 2g to the AAS markers gives λ ≈ 0.24 and A ≈ 250 MHz, so AAS is no longer the extreme case the paper singles out. **Resolves it:** fits to ln 2g with residuals, more separations, and amplitudes quoted at M1.

#### I-5: Causes of the deviations are not isolated (C-02, C-05, C-07)

A two-mode splitting does not depend on the branch slopes at first order, and the 1/sqrt(v_g) factor that improves the AAA ratio worsens the AAS one (1.94 to 2.25 against 2.03). The Bloch phase is already part of η; the quoted near-π phase step is 104° by the paper's numbers. Hybridization of the AS branches is shown, but its causal role rests on two ASS points. **Resolves it:** controlled recalculations that change one factor at a time.

## 4. Minor and cosmetic points

- 2g is specific to the 11a supercell (scales as 1/sqrt(N)); no mesh convergence is shown (A-01).
- L1 has 13 listed modes, not 14 (A-02).
- AAS crossings are no more alike in k and v_g than the AAA pair (B-03); the ASA exclusion needs a criterion (B-04).
- Phase step at k = 0.579 π/a is 104° (C-04).
- "Frequency-doubled response not observed" needs a line-shape analysis (E-02).
- Q = 620 has no uncertainty, includes the 2 µs pulse bandwidth and depends on the unstated line model; it is likely low (E-05). Its literature comparison gives no number (E-06).
- Fig. 12(d) shows strong modulation in the lower crystal bands; App. F's sentence holds only if it means nothing specific to the waveguide, and should say so (E-08).
- Fig. 5 panel labels (k = 0.2, 0.33, 0.46) disagree with the caption (0.1, 0.25, 0.4) (C-06).
- The L1 SSS value is compared with the excluded L0 ASA value (D-04).
- Fig. 8 caption ends mid-sentence; Fig. 10 column labels use d/2 and the caption h/2; 1.069 vs 1.067 MHz; Ref. 43 analyses Δ = 0.6a while this paper uses √3a/4 without comment.

## 6. References

Ref. 43 supports the geometry and the symmetry arguments, with a different waveguide offset. Ref. 56 supports the Q comparison only to order of magnitude. Refs. 54 and 51 support the read-out method, using a time-modulated Lorentzian that this paper does not mention. Ref. 55 was read as an abstract only and does not settle the selectivity statement. DOI records of the paper's references were looked up; two lookups failed and the book in Ref. 45 is recorded as 2014 rather than 2013.

## 7. Methods

Sound: symmetry classification, clear anticrossing extraction, a local quantum-dot probe, pulsed excitation, off-cavity reference points, disclosed exclusion and a stated caveat on the fits. Gaps: no convergence study; no sensitivity analysis of the correlation; log-scale fit failure; unstated line model and laser timing; no coupling-dependent control; simulated scaling and measured device have different proportions; no data statement.

## 8. What would settle the open questions

1. Cavity response against cavity–waveguide separation, or with the waveguide interrupted (I-2).
2. Full simulated spectrum of the fabricated L2 design with tolerances (I-3).
3. Stress-overlap calculation for all crossings and an out-of-sample test (I-1).
4. Log-space fits and convergence tests (I-4).
5. One-factor-at-a-time recalculations for the deviations (I-5).

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: overlap primarily governs the coupling | established in part |
| B-05: strong correlation after m_eff rescaling | established in part |
| E-10: experimental evidence of cavity–waveguide coupling | established in part |
| E-04: resonance observed in the QD broadening | established |
| E-12: good agreement of 398 and 395 MHz | established in part |
| F-01: overlap as design parameter with practical guidelines | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2g from supercell anticrossing | 1 | Partially Supported | Minor | Medium |
| A-02 | L2/L1/L0 mode counts | 1 | Contradicted | Minor | High |
| A-03 | m_eff and x_zpf | 1 | Supported | none | High |
| A-04 | SS group velocity | 1 | Supported | none | Medium |
| B-01 | range of 2g | 1 | Supported | none | High |
| B-02 | AAS ratios | 1 | Supported | none | High |
| B-03 | AAS k and v_g comparable | 1 | Partially Supported | Minor | High |
| B-04 | ASA delocalized | 1 | Partially Supported | Minor | Medium |
| B-05 | r = 0.93, 0.99 | 2 | Partially Supported | Major | High |
| B-06 | overlap primarily governs g | 2 | Partially Supported | Major | Medium |
| C-01 | AAA ratio with v_g | 1 | Supported | none | High |
| C-02 | deviations from v_g | 2 | Unsupported | Major | Medium |
| C-03 | phase at small k | 1 | Supported | none | High |
| C-04 | near-π phase at large k | 1 | Contradicted | Minor | High |
| C-05 | Bloch phase weakens g | 2 | Unsupported | Major | Medium |
| C-06 | AS branches exchange profiles | 1 | Supported | none | High |
| C-07 | hybridization mechanism | 2 | Partially Supported | Major | Medium |
| D-01 | single-exponential distance law | 2 | Contradicted | Major | High |
| D-02 | A–λ tendency | 2 | Unsupported | Major | High |
| D-03 | L1 multimode mixing | 1 | Supported | none | Medium |
| D-04 | L1 SSS 22 MHz | 1 | Supported | none | High |
| E-01 | device band gaps | 1 | Supported | none | Medium |
| E-02 | AS suppressed | 1 | Partially Supported | Minor | Medium |
| E-03 | SAW selectivity | 1 | Supported | none | Medium |
| E-04 | resonance observed | 1 | Supported | none | High |
| E-05 | Q = 620 | 1 | Partially Supported | Minor | Medium |
| E-06 | Q vs literature | 1 | Partially Supported | Minor | Medium |
| E-07 | PhC silent in gap | 1 | Supported | none | Medium |
| E-08 | no waveguide signal in PhC bands | 1 | Partially Supported | Minor | Medium |
| E-09 | gap features = SS | 1 | Supported | none | Medium |
| E-10 | evidence of coupling | 2 | Partially Supported | Major | Medium |
| E-11 | only SSS near 398 MHz | 1 | Unsupported | Major | High |
| E-12 | 398 vs 395 MHz | 1 | Partially Supported | Major | Medium |
| E-13 | SS dominates | 1 | Supported | none | Medium |
| F-01 | overlap as design rule | 2 | Partially Supported | Major | Medium |
| F-02 | two design strategies | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Rosiński, M. Gawełczyk, M. Weiß, H. J. Krenner, P. Machnikowski, Coupling quantum dots to elastic waves in a phononic crystal waveguide, Phys. Rev. Applied 26, 024038 (2026) | full_text | confirmed |
| C-002 | D. Hatanaka and H. Yamaguchi, Real-space characterization of cavity-coupled waveguide systems in hypersonic phononic crystals, Phys. Rev. Applied 13, 024005 (2020) | full_text | confirmed |
| C-003 | M. Weiß et al., Multiharmonic frequency-chirped transducers for surface-acoustic-wave optomechanics, Phys. Rev. Applied 9, 014004 (2018) | full_text | confirmed |
| C-004 | A. Vogele et al., Quantum dot optomechanics in suspended nanophononic strings, Adv. Quantum Technol. 3, 1900102 (2020) | full_text | confirmed |
| C-005 | A. V. Korovin et al., Conversion between surface acoustic waves and guided modes of a quasi-periodic structured nanobeam, J. Phys. D: Appl. Phys. 52, 32LT01 (2019) | abstract | confirmed |
| C-006 | P. J. Roache, Quantification of uncertainty in computational fluid dynamics, Annu. Rev. Fluid Mech. 29, 123 (1997) | abstract | confirmed |

## Appendix C: Limits of this review

No data, mesh files or code are available, and no FEM was rerun. Marker values from Fig. 6(a) and the peak position in Fig. 8(d) were read from rendered images. Ref. 55 and the Roache review were read as abstracts only; other cited works were read as arXiv preprints, not the published versions. Most of the paper's background references were checked by record only. The waveguide-loading and linewidth figures are this review's order-of-magnitude calculations under stated assumptions.
