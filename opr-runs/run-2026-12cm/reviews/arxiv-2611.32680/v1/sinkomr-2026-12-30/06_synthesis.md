# Review of "Probing the Rung-Mott Insulator in Bosonic Two-Leg Ladders"

| | |
|---|---|
| Paper | arXiv:2611.32680v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-30 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds two-leg Bose-Hubbard ladders with projected light barriers, images them site by site, and reports signatures of the rung-Mott insulator (RMI): high rung parity, a modulation resonance above the calculated gap, and reduced compressibility. The rise of rung parity with rung coupling is established (B-01, B-02, E-01), as are the ordering of the resonance above the DMRG gap (C-02) and a reduced compressibility at half filling (D-04). The quantitative explanation of the spectra and the incompressibility statement in the conclusions are established only in weaker forms. The most important reason: the model that "explains" the resonances has a leg bias that is not measured, is scaled with J⊥, and at the largest coupling is nearly twice the size the text assigns to it.

**In plain language.** The experiment arranges ultracold atoms in small ladder-shaped traps and sees them tend to sit one per rung, as theory expects. Shaking the lattice disturbs this at particular frequencies. The frequencies are higher than the simplest prediction, and the paper's explanation is plausible but not yet pinned down. The atoms resist compression measurably but modestly, which is short of showing them incompressible.

## 2. What the paper establishes

- Five site-resolved two-leg ladders made with projected barriers, without a superlattice (A-01, A-02, E-04).
- Rung parity rises from about 0.5 to 0.75 as V∥ increases at V⊥ = 5 Er, consistent with a finite-temperature crossover towards the RMI (B-01, B-02, E-01), and behaves as expected with atom number (B-06, B-07).
- The measured resonance centres rise with J⊥/J∥ and lie above the calculated gaps at all five points (C-02).
- Simulations show how several transitions merge into one broad resonance under strong drive (C-07), and that resonances may persist when T exceeds the gap (C-10).
- The compressibility of the strongly coupled ladder dips by about 23% at half filling (D-04), and lattice-modulation spectroscopy resolves a resonance (C-01).
- The J⊥/J∥ = 1 ladder has a compressibility maximum where the strongly coupled ladder has a shallow minimum (D-06).
- Methods done well: the atom-number dependence is shown openly, finite-temperature and time-dependent many-body simulations are used, and system size is scanned.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The imperfection that carries the explanation of the spectra is not pinned down (C-04, C-05, C-06)

The upper bias used in Fig. 3 is 1.1 J⊥ = 147 Hz at J⊥/J∥ = 27. The text calls this about 5% of the barrier of about 3U, but 5% of 3 × 548 Hz is 82 Hz (Table I). Because ε_B is quoted in units of J⊥, the allowed bias in hertz varies from 22 to 147 Hz across the five points without a stated physical reason. The Fig. S1 caption says positioning errors give up to about five times the 0.23 J⊥ confinement bias, but shows no calculation. The band is wide (30-130 Hz at J⊥/J∥ = 4), no simulated spectrum is shown for its upper edge at low ratios, the simulations hold the bias fixed although the small measured leg imbalance means a large bias would have to vary between runs, and the simulations are at zero temperature. The data are therefore compatible with the model, not quantitatively explained by it. Resolve with a measured ε_B per data set and simulated spectra at fixed parameters laid over all five measured spectra.

#### I-2: Incompressibility is shown only as a shallow dip (D-05)

Fig. 4(b) has a minimum about 23% below the neighbouring maxima. The J⊥/J∥ = 1 data never fall below that minimum on the Mott side, so no comparison of incompressible regimes is made. An isolated-rung estimate by this review gives a similar dip at T = 7.9 J∥ and none at 12 J∥. The supported statement is a reduced compressibility at half filling, consistent with a finite-temperature precursor of the RMI.

## 4. Minor and cosmetic points

- A-03: 5% leakage of a 3U barrier is 82 Hz, not the quoted disorder of 12.5 Hz; no route to 12.5 Hz is given.
- B-03: 12(2) J∥ is the centre of a band for two chosen temperatures, while the density fit of Fig. S2(a) gives 7.9(2) J∥. Both are below the 27 J∥ gap. Give a fitted temperature.
- C-01 (Supported, with a note): the off-resonance R in the Fig. 3(b) inset is 0.47, against 0.75 in Fig. 2(b). Averaging over 16 rungs with 6-16 atoms can account for it, but the region and an unmodulated reference should be given, with all five spectra.
- D-03: Fig. 4(b) is about twice the slope of the densities in Fig. S2(c,d); state the normalisation. The text also cites a Fig. 4(c) that does not exist.
- C-08: Sec. B II 2 says the band runs from 0.56 to 1.1 J⊥; the caption and Fig. S3 show 0 to 1.1 J⊥.
- C-09: the Fig. S3 caption gaps (0.75 J⊥, 0.49 J⊥) should be about 1.33 J⊥ and 1.24 J⊥.
- C-03: the zero-bias shift follows from where the spectral weight lies; drive broadening merges the lines.
- B-04: some V⊥ points lie up to about 3 error bars above the theory band.
- B-05: the stated mechanism for R ≈ 0.5 is not isolated; kBT above J⊥ suffices.
- D-01: low variance above 20 atoms holds only at small energy offset.
- D-02: fit results and parity treatment are incomplete.
- D-07: Ref. [36] shows density profiles, not a compressibility curve.
- E-02: no excitation dynamics is measured.
- No data or code availability statement; numbers of runs per point are not given.
- Wording: the introduction contains a duplicated, garbled sentence about hard-core bosons at incommensurate filling.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[20] supports the finite-U RMI theory (read as preprint). [27] supports the sentence it is cited for and also presents its anti-correlations as fractional-Mott behaviour in a flux ladder, context worth stating. [34] supports the modulation method. [36] supports parity detection and finite-temperature Mott profiles but only in part the compressibility comparison. The other records with identifiers matched in one lookup; their content was not read.

## 7. Methods

Preparation and drift tracking are described well, but estimates of the leg offset disagree. Parity selection is disclosed; averaging regions and run counts are not. Thermometry needs a fit and reconciliation. Modulation spectroscopy has good supporting numerics but lacks a reference spectrum, four spectra, a stated averaging region and a calibrated bias. The compressibility analysis is a sensible local-density construction with an unclear normalisation. No data or code statement.

## 8. What would settle the open questions

1. Measured ε_B per data set and finite-temperature (or at least fixed-parameter) simulations overlaid on the spectra (I-1).
2. n(μ) at lower temperature, or to larger μ, showing plateaus; restated κ normalisation (I-2).
3. Temperature fits to Fig. 2 and to every density profile (B-03).
4. Unmodulated reference R at the same hold time and region, with all five spectra (C-01).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: ladders from programmable potentials | established |
| B-01: parity rises with V∥ | established |
| B-02: crossover towards RMI | established |
| E-01: RMI identified by rung occupation | established |
| C-01: spectroscopy of the RMI | established |
| C-02: resonance above the gap | established |
| C-04: agreement with a leg bias | established in part |
| C-05: shift quantitatively explained | established in part |
| D-04: reduced compressibility at half filling | established |
| D-05: incompressible nature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ladders from programmable potentials | 1 | Supported | none | High |
| A-02 | Geometry of each realisation | 1 | Supported | none | High |
| A-03 | Disorder from barrier leakage | 2 | Unsupported | Minor | High |
| B-01 | Rung parity rises with V∥ | 2 | Supported | none | High |
| B-02 | Crossover from superfluid towards RMI | 2 | Supported | none | Medium |
| B-03 | Temperature inferred from the parity | 2 | Partially Supported | Minor | High |
| B-04 | Parity falls with V⊥, agreeing with theory | 2 | Partially Supported | Minor | High |
| B-05 | Why the parity saturates at large V⊥ | 2 | Unsupported | Minor | Medium |
| B-06 | Parity at high atom number | 1 | Supported | none | High |
| B-07 | Optimal atom number | 1 | Supported | none | High |
| C-01 | Spectroscopy of the RMI | 2 | Supported | none | Medium |
| C-02 | Resonance above the gap | 2 | Supported | none | Medium |
| C-03 | Power broadening as cause of the shift | 2 | Partially Supported | Minor | Medium |
| C-04 | Agreement once a leg bias is included | 2 | Partially Supported | Major | High |
| C-05 | Shift quantitatively explained | 2 | Partially Supported | Major | High |
| C-06 | Size of the largest bias | 2 | Contradicted | Major | High |
| C-07 | Weak drive resolves the lines | 1 | Supported | none | High |
| C-08 | What bounds the shaded band | 1 | Contradicted | Minor | High |
| C-09 | Gaps quoted under Fig. S3 | 1 | Contradicted | Minor | High |
| C-10 | Spectral response above the gap temperature | 1 | Supported | none | Medium |
| D-01 | Low variance at high atom number and near 10 | 1 | Partially Supported | Minor | Medium |
| D-02 | Parameters of the density fit | 2 | Partially Supported | Minor | Medium |
| D-03 | Compressibility as plotted | 2 | Contradicted | Minor | High |
| D-04 | Reduced compressibility at half filling | 2 | Supported | none | Medium |
| D-05 | Incompressibility compared with the Mott insulator | 2 | Partially Supported | Major | High |
| D-06 | Behaviour of the weakly coupled ladder | 1 | Supported | none | High |
| D-07 | Similarity to earlier observations | 1 | Partially Supported | Minor | High |
| E-01 | RMI identified by rung occupation | 2 | Supported | none | Medium |
| E-02 | Insight into excitation dynamics | 1 | Partially Supported | Minor | Medium |
| E-03 | Previous work on interacting ladders | 1 | Supported | none | High |
| E-04 | Platform for other geometries | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Carfora et al., Phys. Rev. A 114, 023301 (2026) | full_text | confirmed |
| C-002 | Sherson et al., Nature 467, 68 (2010) | full_text | confirmed |
| C-003 | Impertro et al., Nat. Phys. 21, 895 (2025) | full_text | confirmed |
| C-004 | Ma et al., Phys. Rev. Lett. 107, 095301 (2011) | full_text | confirmed |

## Appendix C: Limits of this review

- All four sources were read as arXiv preprints; published versions were not opened. No Major finding rests on them.
- Only the sources above were read; other references were checked as records only. Ref. [38], cited for the definition of disorder strength, was not read.
- Raw data are not available; values read off plots carry the stated reading uncertainties.
- The isolated-rung estimates are this review's own (including the 16-rung average, which assumes a centred harmonic trap), neglect J∥, and are used as order-of-magnitude checks, not as a replacement for the paper's numerics.
