# Review of "Fermi surface and field-induced Lifshitz transition in the antiferromagnet NbMnP exhibiting an anomalous Hall effect"

| | |
|---|---|
| Paper | arXiv:2611.02360, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Shubnikov–de Haas oscillations in antiferromagnetic NbMnP, compares low-field frequencies and masses with DFT, and reports a field-induced Lifshitz transition. The oscillation data and the field dependence of the spectrum hold up, including under the review's reanalysis of the plotted trace. The Lifshitz interpretation is not established: the evidence is a redistribution of spectral weight at one angle of one sample, and magnetic breakdown, which can produce the same, is not considered. The agreement with DFT is real in scale but weakly discriminating, and the factor-of-two mass enhancement applies to four of the five tabulated branches.

**In plain language.** The measurements show that the electrons' orbit pattern in this magnet changes in a strong magnetic field. The paper says this means the electron energy surface changes its shape in a fundamental way. That may be so, but there is another well-known explanation that has not been ruled out. The match between measurement and computer calculation is reasonable but not tight.

## 2. What the paper establishes

- SdH oscillations are observed in high-quality crystals at two facilities, with main low-field frequencies reproduced between ranges and samples (B-03, B-04).
- The magnetoresistance behaves as described (B-01, B-02), and the magnetic structure used matches the neutron work (A-04).
- The spectrum at φ = 50° depends clearly on the field window (D-01); the review recovered the trace from the PDF and reproduced this. The upper branch moves upward while the lower one stays near 345 T (D-02).
- Masses of γ, δ, ε and ζ are about 1.4 electron masses (C-04); the fitted lines in Fig. S4 reproduce them.
- The smoothed dρ/dB has a maximum near 23 T (D-07).

## 3. Main problems

### 3.1 Critical

#### I-1: A change of Fermi-surface topology is not shown (D-06)

The case is the loss of the δ frequency and the appearance of ψ near 700 T at one angle. Magnetic breakdown between the closely spaced spin-split sheets can move amplitude to larger orbits without any topology change, and is expected to grow with field; harmonics and continuous deformation are further possibilities. No mass or temperature dependence for ψ, no second probe and no field-dependent calculation is given. The authors could reply that a lost and a new frequency is also the dHvA signature in the cited CeIrIn5 study, and that Fig. 2 shows high-field differences at other angles. That study, however, also measured the new frequency's mass and saw the loss at all measured orientations, with thermopower and torque anomalies (its magnetization showed none); the CeBiPt study has a Hall carrier-number change. What would resolve it: amplitude and mass analysis versus field and angle against a breakdown network, a second probe (Hall, torque, thermopower or magnetization, where a null magnetization alone would not exclude a transition), and field-polarized DFT. The transition may still exist.

### 3.2 Major

#### I-2: The disappearance of δ is only partly established (D-04)

ψ is reproducible. Short top-field windows resolve 64–86 T and a least-squares fit allows a 345 T term of 0.16–0.53 × 10⁻³ there (0.33 at 15–22 T), though these fits are poorly constrained. The data show a relative loss of weight, not a demonstrated disappearance. Weak 342–354 T weight is also present in the review's short windows nearest the top field. An amplitude bound at higher field would settle it.

#### I-3: Agreement with DFT is weakly discriminating, so the general reliability statement is too broad (C-01, E-01)

Between 360 and 620 T an arbitrary frequency lies on average 15 T from one of the six calculated orbits in Table I; the assigned γ–ζ lie 3–38 T away (mean 22 T; assigned by angle dependence, not nearest distance), and α is 37 % off. Angle dependence helps, but no quantitative comparison or alternative magnetic state is shown. The calculation gets the pocket sizes about right for NbMnP; one tentative comparison does not show reliability for developing functional antiferromagnets.

#### I-4: "Effective masses are enhanced by two" holds for γ–ζ, not α (C-05)

α has m*/m_band = 0.69/0.79 = 0.87. γ–ζ give 1.7–1.9 (δ: 1.8 with band 59, 3.6 with band 63). The body says γ, δ, ε, ζ; the abstract does not.

#### I-5: No transport consequence of the field-dependent Fermi surface is shown (E-02)

The spectrum changes, but no feature of ρ(B) is demonstrated to require it; the 23 T feature is linked only by field value. A transport model or Hall analysis would settle it.

## 4. Minor and cosmetic points

- The STFT window of 0.0859 T⁻¹ equals the whole 1/B record of Fig. 4(a); a window near 0.0215 T⁻¹ reproduces Fig. 4(b) (D-05, verdict Contradicted).
- The sweep of χ into δ depends on the window width (D-03).
- The second harmonic of ε is 998 T, so it cannot explain 800–900 T features; γ+δ = 839 T is another candidate (C-03).
- Orbit assignments are tentative and not unique (C-02).
- Ref. [8] reports a twofold AHC difference, not "nearly unchanged" (A-02). Ref. [6] gives 276, not 273 (A-03).
- Sample O is undefined and sample B is absent from Table I (A-07); other samples are not shown (A-06).
- Fig. S4 curves are vertically offset without saying so, and the field used in the fits is not stated (C-04).
- Mass-enhancement comparisons mix cyclotron and ARPES ratios (C-07); the MnP value 2.8 could not be checked (C-08).
- The electron–phonon and electron–electron attribution is not separated from spin fluctuations or band error (C-06).
- The link of the 23 T feature to the transition, its rarity, the role of spin splitting and the deformation scenario are asserted (D-08, D-09, D-11, D-12).
- CeBiPt is a low-carrier semimetal, not a heavy-fermion system (D-10).

## 6. References

Refs. [3], [9], [17], [23] support their use. [6], [8], [19], [21] support it in part (276 vs 273; twofold AHC change; ARPES ratio; material class). Ref. [18] was not opened; [15], [16] were read only as abstracts and do not show the 2.8. The citations to [1], [2], [7], [10]–[14], [20], [22], [24]–[31] were not checked for content beyond what is noted in the citations table.

## 7. Methods

Sound: two facilities, two samples, wide angle range, LK fits consistent with the table. Gaps: background and window details, the misstated STFT window, no discriminating measure for orbit assignment, no breakdown analysis, no data or code statement. The review's scripts and output are in `reanalysis/`.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) temperature and angle dependence of ψ and the other high-field amplitudes, with a mass for ψ, tested against magnetic breakdown; (2) a second probe through 15–40 T (Hall, torque, thermopower or magnetization), or a field-polarized band calculation showing the sheet that changes topology.

Then: STFT parameters and width tests; per-sample data; a figure of merit for DFT agreement including alternative magnetic states; deposited raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: low-field frequencies well described by DFT | established in part |
| C-05: masses enhanced about twofold | established in part |
| D-01: spectrum evolves markedly at high field | established |
| D-06: field-induced Lifshitz transition | not established |
| E-01: DFT is a reliable development tool | established in part |
| E-02: field-induced Fermi-surface changes matter for high-field transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | AHE size from ref. [6] | 1 | Supported | none | Medium |
| A-02 | AHC "nearly unchanged" across samples | 1 | Partially Supported | Minor | High |
| A-03 | Calculated AHC 273 or 366 | 1 | Partially Supported | Cosmetic | High |
| A-04 | Magnetic structure | 1 | Supported | none | Medium |
| A-05 | RRR of samples B and R | 1 | Supported | none | Low |
| A-06 | Consistency of other samples | 1 | Cannot Evaluate | Minor | High |
| A-07 | Table I averages over A, O, R | 1 | Cannot Evaluate | Minor | High |
| B-01 | Magnetoresistance shapes | 1 | Supported | none | High |
| B-02 | Magnitude versus topological semimetals | 1 | Supported | none | Low |
| B-03 | Low- and high-field spectra | 1 | Supported | none | Medium |
| B-04 | Angular symmetry | 1 | Supported | none | Medium |
| C-01 | Low-field frequencies described by DFT | 2 | Partially Supported | Major | Medium |
| C-02 | Orbit assignments | 2 | Partially Supported | Minor | Medium |
| C-03 | 800–900 T as second harmonics | 1 | Partially Supported | Minor | High |
| C-04 | Masses of γ–ζ and band masses | 2 | Supported | none | High |
| C-05 | Factor-of-two mass enhancement | 2 | Partially Supported | Major | High |
| C-06 | Origin of the enhancement | 2 | Partially Supported | Minor | Medium |
| C-07 | Enhancements quoted for MnSi, Mn3Sn, Mn3Ge | 1 | Supported | none | Medium |
| C-08 | MnP enhancement 2.8 | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Spectrum evolves with field | 2 | Supported | none | High |
| D-02 | γ(ε) shifts, δ stays | 2 | Supported | none | Medium |
| D-03 | χ rises and merges with δ | 2 | Unsupported | Minor | Medium |
| D-04 | δ disappears and ψ emerges | 2 | Partially Supported | Major | Medium |
| D-05 | Stated STFT window | 1 | Contradicted | Minor | High |
| D-06 | Lifshitz transition | 3 | Unsupported | Critical | Medium |
| D-07 | Derivative maximum near 23 T | 1 | Supported | none | Medium |
| D-08 | Background feature linked to the transition | 2 | Unsupported | Minor | Medium |
| D-09 | Rarity of the transition | 2 | Unsupported | Minor | Medium |
| D-10 | Heavy-fermion examples | 1 | Partially Supported | Cosmetic | High |
| D-11 | Role of spin splitting | 2 | Unsupported | Minor | Medium |
| D-12 | Deformation scenario | 2 | Unsupported | Minor | Medium |
| E-01 | DFT as a reliable design tool | 2 | Partially Supported | Major | Medium |
| E-02 | High-field transport needs field-dependent Fermi surface | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Matsuda et al., Noncollinear spin structure with weak ferromagnetism in NbMnP, Phys. Rev. B 104, 174413 (2021) | abstract | confirmed |
| C-002 | Kotegawa et al., Large anomalous Hall effect and unusual domain switching in an orthorhombic antiferromagnetic material NbMnP, npj Quantum Materials 8, 56 (2023) | full_text | confirmed |
| C-003 | Arai et al., Intrinsic Anomalous Hall Effect Arising from Antiferromagnetism as Revealed by High-Quality NbMnP, J. Phys. Soc. Jpn. 93, 063702 (2024) | full_text | confirmed |
| C-004 | Terada et al., Nodal-line-enhanced quantum geometric effects: anomalous and nonlinear Hall effects in the parity-mixed antiferromagnet NbMnP, arXiv:2601.08317 (2026) | full_text | confirmed |
| C-005 | Nayak et al., Large anomalous Hall effect driven by a nonvanishing Berry curvature in the noncolinear antiferromagnet Mn3Ge, Science Advances 2, e1501870 (2016) | abstract | confirmed |
| C-006 | Wilde et al., Symmetry-enforced topological nodal planes at the Fermi surface of a chiral magnet, Nature 594, 374 (2021) | full_text | confirmed |
| C-007 | Changdar et al., Weak electronic correlations observed in magnetic Weyl semimetal Mn3Ge, J. Phys.: Condens. Matter 36, 125502 (2023) | full_text | confirmed |
| C-008 | Takase et al., Low Temperature Specific Heat of MnP; Experiment and Analysis, J. Phys. Soc. Jpn. 47, 531 (1979) | abstract | confirmed |
| C-009 | Kawakatsu et al., De Haas-van Alphen Experiment and Fermi Surface Properties in Field-Induced Ferromagnetic State of MnP, J. Phys. Soc. Jpn. 88, 044705 (2019) | abstract | confirmed |
| C-010 | Kozlova et al., Magnetic-Field-Induced Band-Structure Change in CeBiPt, Phys. Rev. Lett. 95, 086403 (2005) | full_text | confirmed |
| C-011 | Aoki et al., Field-Induced Lifshitz Transition without Metamagnetism in CeIrIn5, Phys. Rev. Lett. 116, 037202 (2016) | full_text | corrected |
| C-012 | Husstedt et al., Slow magnetic quantum oscillations in the c-axis magnetoresistance of UTe2, arXiv:2503.11525 | full_text | confirmed |
| C-013 | Kuroda et al., Evidence for magnetic Weyl fermions in a correlated metal, Nature Materials 16, 1090 (2017) | metadata | unverified |
| C-014 | D. Shoenberg, Magnetic Oscillations in Metals, Cambridge University Press (1984) | none | unverified |

## Appendix C: Limits of this review

- One trace (Fig. 4a) and Fig. S4 were digitized from vector graphics; axis calibration was read from tick positions. Raw data were not available, and the reanalysis uses its own background and window choices.
- No other angle or sample was reanalysed.
- Shoenberg's book, ref. [18] and several background references were not opened; some sources were read only as abstracts.
- No independent DFT calculation was made.
- Checklist benchmarks from the core cards were used as method guidance and are not cited here as evidence.
