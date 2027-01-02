# Review of "Unconventional Superconductivity in the Chiral Topological Semimetal Ag2Pd3S"

| | |
|---|---|
| Paper | arXiv:2606.29767v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports superconductivity near 1.1 K in polycrystalline Ag2Pd3S, a fully gapped state that breaks time-reversal symmetry (TRS), multifold fermions in the computed bands, and a loop-supercurrent order parameter. Bulk superconductivity and the symmetry-enforced band crossings stand. The central result, TRS breaking, is not established: in neither zero-field µSR run does the relaxation rate change at TC. In the first it is still elevated at 1.24 and 1.50 K, above TC; in the second it scatters without trend. The structure table gives coordinates for the space group of opposite handedness to the one claimed, and the two specific-heat figures disagree near TC.

**In plain language.** The material does become superconducting at about one degree above absolute zero. The headline claim is that the superconductor also creates tiny magnetic fields of its own, but the paper's measurements do not show such a signal appearing when superconductivity sets in. Several other statements need correction.

## 2. What the paper establishes

- Bulk superconductivity with onset near 1.1 K, shown by resistivity, magnetization and specific heat (B-01).
- A phase with the expected composition and the cubic β-Mn-type structure at XRD and EDAX sensitivity (A-02).
- Type-II, weak-coupling superconductivity with a critical field far below the Pauli estimate (B-05, B-06, B-08).
- A transverse-field µSR superfluid density that saturates at low temperature and is followed by a one-gap curve (C-06), and no static magnetic order (D-05).
- Computed multifold crossings, with types and charge magnitudes that follow from symmetry, and Pd-4d weight at the Fermi level (E-01 to E-03).

Data reaching 0.02 K in µSR and 60 mK in specific heat, and a second zero-field run, are good features of the study.

## 3. Main problems

### 3.1 Critical

#### I-1: Time-reversal symmetry breaking is not shown (D-01, D-02, D-03, D-04, D-06)

Values below were read from the vector drawing of the Fig. 2 insets.

- Run 1: Δ is 0.295-0.340 µs^-1 up to 1.00 K, but still 0.288(16) at 1.24 K and 0.278(21) at 1.50 K. It is lower only at 2.2 K (0.212). The dashed "TC" line is drawn at 1.38 K, although TC is given as 1.1 K.
- Run 2: ten values between 0.218 and 0.289 with no order in temperature. The lowest temperature gives 0.245, 0.5 K gives 0.218, and 2 K gives 0.278. The difference of means across 1 K is 0.011 ± 0.017 µs^-1. This does not reproduce run 1.
- PCA of run 2 shows a step, but uses 7 of the 10 temperatures (0.1, 0.5 and 1.5 K are absent), does not describe its preprocessing, and by the paper's own statement cannot say which relaxation channel changed.
- No longitudinal-field test and no electronic rate Λ(T) is shown.

The data do not exclude a small spontaneous field; they do not show one. The priority claim (D-06) falls with it.

![Zero-field relaxation rate against temperature for both runs](figures/zf_delta.png)

*What to look at: no step at 1.1 K (red line) in either run. Redrawn by the review from the insets of Fig. 2d and 2e of R. K. Kushwaha et al., arXiv:2606.29767v1.*

**Would resolve it:** dense high-statistics zero-field runs through TC with several points above it, longitudinal-field decoupling, and Δ and Λ both reported.

### 3.2 Major

#### I-2: The stated handedness conflicts with the structure table (A-01, A-03)

Applying the symmetry operations of P4132 (No. 213) to Table S1 gives 24, 8 and 8 sites for Pd, Ag and S; P4332 (No. 212) gives the required 12, 8 and 4. The table therefore describes P4332, which is the group reported for coldwellite [C-001], the mineral the paper calls the opposite hand. Separately, powder XRD on a polycrystal cannot tell the two hands apart or exclude a mixture. The chiral β-Mn structure type stands.

**Would resolve it:** single-crystal absolute-structure refinement (Flack parameter) and a corrected table.

#### I-3: The specific heat does not support an isotropic one-gap state (C-01, C-02, C-03, C-07)

- Fig. 1f and Fig. S3 disagree near TC (13.3 against 11.2 mJ/mol K at 0.93-0.95 K). Fig. 1f symbols are evenly spaced, show no visible scatter, and are not explained.
- In Fig. S3, C/γT stays at 0.36-0.41 between 0.06 and 0.17 K; a full gap with Δ/kBTC = 1.43 gives nearly zero.
- The stated α = 1.43 model, computed here [C-008], does not reproduce the plotted curve, and no other model is shown.
- Δ/kBTC is 1.43 from specific heat and 1.23 from µSR, both below the isotropic weak-coupling 1.76.

The µSR saturation still argues against line nodes on the dominant Fermi surface, so a nodeless gap remains possible; "isotropic" and a full gap throughout the sample are not shown.

![Electronic specific heat from two figures of the paper and the stated model](figures/cel_comparison.png)

*What to look at: the two data sets near 0.95 K, and the low-temperature points above the model. Replotted by the review from Fig. 1f and Fig. S3 of R. K. Kushwaha et al., arXiv:2606.29767v1 (β T³ subtracted from S3); the grey curve is the review's calculation.*

**Would resolve it:** the measured Cp table, a residual-term fit and competing gap models.

#### I-4: Unconventional and loop-supercurrent pairing lack a basis (F-03, G-01)

Both rest on TRS breaking (I-1). The loop-current state is allowed by symmetry, but no quasiparticle spectrum is computed, so its full gap is not shown, and nothing selects the two-fold channel. The source of the construction says such a spectrum may be fully gapped, not that it must be [C-005]. What stands is superconductivity in a chiral multifold metal.

**Would resolve it:** establishing TRS breaking, then a band-resolved gap calculation.

## 4. Minor and cosmetic points

- The text says TC = 1.1(2) K is consistent with refs. [37-40]. Ref. [39] reports 1.10 K [C-009], but ref. [38], single crystals of the same compound, reports 2.25 K [C-002] and the difference is not mentioned; the abstract of ref. [37] reports no superconductivity (B-02).
- λ(0): 376 nm in the text, but Fig. 2c and p. 14 give λ^-2 = 4.6 µm^-2 (466 nm); Eq. 3 as printed omits a cube and would give 421 nm (C-05).
- TC/λ^-2 = 0.19 lies outside the unconventional range of 1-20 quoted on the same page (C-08).
- Uncertainties on HC1, θD (±3 K should be about ±37 K), λGL, κ and HP are understated (B-03, B-07).
- HC2(0) exceeds the WHH estimate without comment; the "220 mT" label in Fig. 1g has no counterpart in Fig. 1i (B-04).
- The specific-heat jump of 1.03 depends on an undescribed idealization (C-04).
- Fig. 4a: the condition β'/β > 0 for TRS breaking is right only for β > 0; the β < 0 half of the diagram is outside the stable region (F-02). Printed T1 and T2 d-vectors do not follow from Table S2 (F-01).
- The Wannier orbital list names Ag 3d and omits Ag 4d and S 3p (E-04).
- Fig. 3(i) is cited but absent; "Fig. 3(c)" means 3(f); the Fermi-surface argument for topology is not an invariant (E-05, E-06).
- The diode and spin-selectivity outlook has no measurement behind it (G-02).
- The statement about conventional B20 superconductors is not shown by the preprint of its reference (G-03).
- The Fig. 2a legend swaps 0.02 K and 1.39 K. The phases in Eq. 24 are the conjugate of those from Eqs. 21-22.

## 6. References

Ref. [39] supports TC near 1.1 K; ref. [38] reports 2.25 K, against the agreement the text states (B-02). Ref. [37] supports the mineral description and gives P4332. Ref. [45] supports Eq. 3 only with the cube restored. Ref. [58] supports the compatibility of loop-current order, not its realization here. Refs. [74] and [7] could not be judged: their preprints lack the statements and the published versions were not opened. Ref. [13] supports the background it is used for. Ref. [50] and ref. [40] were not opened.

## 7. Methods

Transverse-field µSR and the basic bulk probes are sound. Gaps: zero-field analysis without onset or field tests; specific-heat presentation; handedness from powder data; inconsistent λ conversion; understated uncertainties; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical issue: items 1 and 2.

1. New or extended zero-field µSR with dense points across TC and longitudinal-field checks.
2. Release of the existing zero-field files and PCA code, with all temperatures.
3. Measured Cp table and gap-model comparison.
4. Single-crystal structure with Flack parameter.
5. TC comparison with the 2.25 K crystals.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: enantiomorph of coldwellite | established in part |
| B-01: bulk superconductivity, TC = 1.1(2) K | established |
| C-07: fully gapped state | established in part |
| D-01: spontaneous TRS breaking | not established |
| D-06: first chiral topological semimetal with TRS breaking | not established |
| E-01: multifold crossings near EF | established |
| E-02: quasiparticle types and charges | established |
| F-03: loop-supercurrent state | established in part |
| G-01: unconventional superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Right-handed P4132 | 2 | Contradicted | Major | High |
| A-02 | Pure phase | 1 | Supported | none | Medium |
| A-03 | Enantiomorph of coldwellite | 2 | Partially Supported | Major | High |
| B-01 | Bulk SC at 1.1 K | 1 | Supported | none | High |
| B-02 | Agrees with earlier TC | 1 | Partially Supported | Minor | Medium |
| B-03 | HC1(0) | 1 | Partially Supported | Minor | Medium |
| B-04 | HC2(0) | 1 | Partially Supported | Minor | High |
| B-05 | Pauli limit negligible | 1 | Supported | none | High |
| B-06 | Type II | 1 | Supported | none | High |
| B-07 | Debye temperature | 1 | Partially Supported | Minor | High |
| B-08 | Weak coupling | 1 | Supported | none | High |
| C-01 | s-wave best fit | 2 | Unsupported | Major | High |
| C-02 | Isotropic gap from Cp | 2 | Contradicted | Major | High |
| C-03 | Fig. 1f is Cel data | 1 | Contradicted | Major | High |
| C-04 | Cp jump 1.03 | 1 | Partially Supported | Minor | Medium |
| C-05 | λ(0) = 376 nm | 1 | Contradicted | Minor | High |
| C-06 | s-wave fit of λ^-2 | 1 | Supported | none | High |
| C-07 | Fully gapped state | 2 | Partially Supported | Major | Medium |
| C-08 | TC/λ^-2 near unconventional | 2 | Unsupported | Minor | High |
| D-01 | Spontaneous TRS breaking | 3 | Unsupported | Critical | High |
| D-02 | Δ rises below TC | 3 | Contradicted | Critical | High |
| D-03 | Run 2 changes across TC | 3 | Contradicted | Critical | High |
| D-04 | PCA shows onset | 3 | Unsupported | Critical | High |
| D-05 | No magnetic order | 1 | Supported | none | High |
| D-06 | First such compound | 3 | Unsupported | Critical | High |
| E-01 | Multifold crossings | 2 | Supported | none | High |
| E-02 | Types and charges | 2 | Supported | none | Medium |
| E-03 | Pd-4d character | 1 | Supported | none | Medium |
| E-04 | Wannier basis | 1 | Partially Supported | Minor | Medium |
| E-05 | Topological surface states | 2 | Partially Supported | Minor | Medium |
| E-06 | Pockets show topology | 2 | Unsupported | Minor | Medium |
| F-01 | TRS states all nodal | 2 | Partially Supported | Minor | Medium |
| F-02 | β'/β > 0 condition | 1 | Partially Supported | Minor | High |
| F-03 | Loop-supercurrent state | 3 | Partially Supported | Major | High |
| G-01 | Unconventional SC | 3 | Partially Supported | Major | High |
| G-02 | Diode and CISS platform | 3 | Unsupported | Minor | High |
| G-03 | Known chiral SCs s-wave | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McDonald et al. 2015 | abstract | confirmed |
| C-002 | Yoshida et al. 2017 | abstract | confirmed |
| C-003 | Brandt 2003 (arXiv) | full_text | confirmed |
| C-004 | Ghosh et al. 2020 (arXiv) | full_text | confirmed |
| C-005 | Ghosh et al. 2021 (arXiv) | full_text | confirmed |
| C-006 | Gupta et al. 2021 (arXiv) | full_text | confirmed |
| C-007 | Mardanya et al. 2024 (arXiv) | full_text | confirmed |
| C-008 | Johnston 2013 (arXiv) | full_text | confirmed |
| C-009 | Schaak et al. 2005 | abstract | confirmed |

## Appendix C: Limits of this review

- [37], [38] and [39] were read as abstracts only; the open copy of [38] was on a host this session could not reach.
- [3]-[6], [40], [50] and most background references were not opened.
- [45], [13], [58], [74], [7] were read as arXiv versions.
- No raw data or code is available. Plotted values were taken from the PDF's vector graphics; they show what was drawn, not the underlying files.
- The DFT and Wannier calculations were not rerun. No systematic priority search was made.
