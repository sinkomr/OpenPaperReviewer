# Review of "Anomalous Hall Response Induced by Correlated Disorder in the Breathing Kagome Lattice Mn3Sn"

| | |
|---|---|
| Paper | arXiv:2609.09699, v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a hysteretic Hall signal in the kagome-plane (xy) geometry of near-stoichiometric Mn3Sn, which the average magnetic symmetry forbids, and attributes it to short-range orthorhombic distortions and out-of-plane spin canting seen in total scattering, supported by DFT. The signal is measured and vanishes below TN2, and the average-structure, diffraction and symmetry results are largely sound. The attribution is not established. The most important reason is that contacts or a crystal face inclined by roughly 6–17° to the kagome plane, with the field 7–10° from c, would mix the large, allowed Hall components into the xy channel with about the observed size and coercivity. The tests offered do not exclude it, and the in-plane-field loops in Fig. S2b,c suggest that some mixing is present. Separately, the proposed canting, if aligned enough to give a macroscopic σyx, implies a c-axis moment that the paper's magnetization does not show.

**In plain language.** A sideways voltage appears in a measurement direction where the crystal's symmetry says there should be none. The authors explain it by small local irregularities in the atoms and magnetic moments. Slightly tilted contacts and field could produce a similar voltage, and this was not ruled out. The irregularities themselves are suggested by model fits that were not compared with simpler alternatives.

## 2. What the paper establishes

- The crystals are near-stoichiometric and refine well in P63/mmc (A-01, A-02), with k = 0 order below about 440 K and a two-wavevector incommensurate state below about 280 K (A-05, A-06). A conical model fits the 5 K single-crystal data with R = 4.28% (A-07); no earlier 5 K refinement turned up in the works read (A-08, low confidence).
- Lattice and magnetization anomalies accompany the transitions (A-09, A-11).
- A hysteretic Hall voltage appears in the nominal xy geometry at 300 and 350 K with coercivity near 0.8 T and not at 250 K (B-01, B-09, B-10). The larger in-plane loops are narrow and switch with the magnetization (B-05), though not in proportion to it (B-08), and the anomalous Hall response disappears below TN2 (B-06), as an earlier study of flux-grown crystals also found.
- For the coplanar average state, symmetry and DFT allow only the in-plane-axis components (C-01, C-02, C-04).
- A periodic cell with unequal canting has a finite computed σyx (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The intrinsic nature of the xy signal is not shown (B-02, B-11)

The in-plane rotation test (Fig. S2b,c: Hc = 0.10–0.14 T) is presented as ruling out misalignment. It does not. Mixing needs two angles. A field θ from c has an in-plane part H sin θ that switches the in-plane order at H = Hc,in/sin θ, so 0.8 T corresponds to θ = 7–10°. The amplitude needs the current–voltage contact plane inclined by α to the kagome plane: the xy loop (about ±1.7–2 μΩ cm against 7–10 for ρxz and ρzy) needs α ≈ 10–17°. The same contacts also show a loop of about ±1 μΩ cm with the field in the plane (Fig. S2b,c), where the paper's coplanar symmetry gives zero; read as mixing this is α ≈ 6–9°, and the paper does not explain it. A single cut error of about 10° would give roughly both numbers, and the signal would vanish below TN2 with σzx and σyz. These are estimates under a sharp-switching assumption, and nothing shows that a tilt occurred; the point is that the paper's tests cannot tell. Field-tilt series on two or more re-cut and re-contacted crystals would decide it (Hc following 1/sin of the field angle from c, amplitude following the contact geometry).

#### I-2: Short-range canting does not account for a macroscopic σyx (E-04, E-05, E-06)

A macroscopic conductivity follows the symmetry of the ensemble average. The paper's posterior is degenerate between (θ1,θ2) and (−θ1,−θ2), so the average cancels unless a field along c and its history select a sign. With the quoted angles and moment, an aligned state carries about 0.25 μB per formula unit along c, against at most about 0.018–0.065 μB total (Figs. 2c, 1e, whose scales disagree) and no remanence in M∥z (Fig. 6c), although the in-plane weak moment of about 0.006 μB is visible. A remanent aligned fraction of order 1% would give about 1 Ω^-1 cm^-1, not 12, from a computed σyx of order 100; this is an order-of-magnitude estimate. The DFT calculation concerns a periodic cell, not 9 Å clusters, and its size is not compared with the measurement. The disappearance below TN2 is also expected for contact mixing, and the canting was examined only at 300 K. The conclusions about correlated disorder as a transport degree of freedom therefore do not follow. Resolving I-1 first, then finding a hysteretic c-axis moment of the implied size or another selection mechanism, would settle it.

### 3.2 Major

#### I-3: The comparisons with earlier samples run against the cited sources (A-04, B-04, B-13)

The paper says B-type samples have substantially weaker breathing. The B-type refinements in its reference [12] give Mn–Mn differences of 0.19 and 0.23 Å, against 0.18 Å here. It says σzx ≈ 40 is nearly twice previous values; its references [12] and [18] report about 50 and 40–55 Ω^-1 cm^-1 for that component at 300 K, and [20] about 20. The factor of two holds only against [20]. σyz ≈ 55 is above the 40–42 of [23] but not above about 60 in [18], so the abstract's "enhanced" stands only relative to the first report.

#### I-4: The larger Hall values are attributed to a Fermi-level shift without support (C-03)

No calculation at the crystal's doping is given, and published 300 K values do not change appreciably between Mn3.03 and Mn3.06.

#### I-5: The local distortion is admitted by the data but not shown to be required (D-01, D-02, D-03)

No hexagonal model is compared with the orthorhombic one, folding an RMC box gives a cell average whose relation to local motifs is not explained, and RMC and small-box fits give disproportionations of 0.20 and 0.07 Å at 500 K.

#### I-6: Non-coplanar moments are preferred only inside a restricted model (D-04, D-05, D-06)

The coplanar fit is not shown; one correlation length damps both the long-range in-plane order and the canting; one least-squares angle is 1.7 standard errors from zero; and the Bayesian intervals hold other parameters fixed.

## 4. Minor and cosmetic points

- A-03: 295 K atomic coordinates are not tabulated.
- A-10: Tables S2/S3 give a 0.65% change in a from 295 to 220 K; Fig. 1f shows about 0.09%. The 295 K a is about 0.9% above published values.
- A-01: WDS totals reach 106%; the third decimal in Mn3.002 is not meaningful.
- B-03: 12 is 30% of σzx, not 20%.
- B-07: Fig. 2e compares a few works at mixed temperatures and places [37] at a carrier density other than the one that source states.
- B-12: [27] is a theory paper.
- C-05: at most two origins are proposed.
- E-02: σyz is not shown for the distorted cell. E-03: evidence for disorder is suggestive.
- E-07, E-08: the breathing mechanism is speculation, and [31] does not report composition-dependent local distortions.
- Fig. 6 M-axis units appear wrong; χx and χy differ below TN2; data and SM URLs are placeholders.

## 5. Concerns raised at intake

Not applicable (standard review; the run is automated).

## 6. References

[28] supports the symmetry statements, [34] the low-temperature wavevectors, [37] the field-linear σyx. [12] and [18] contradict comparisons made with them, [23] gives its value for the other in-plane component, [31] does not report what it is cited for in E-08, and [27] is theory cited for measurements. [20] and [38] were read only as abstracts. Most sources were read as arXiv versions. Two relevant works are not cited: Sung et al. (arXiv:1804.00116), who saw the anomalous Hall effect of flux-grown Mn3Sn vanish below 275 K, and Wang et al. (arXiv:2306.04312), who reported a multi-k non-coplanar state.

## 7. Methods

Sound: detailed diffraction refinements, high-Q total-scattering data, reported MCMC diagnostics, an average-structure DFT result that matches published work. Gaps: no alignment bound or tilt series for Hall transport, no average-structure or coplanar null for the scattering fits, an unspecified DFT cell, disagreeing lattice constants, an apparent unit error, and no accessible data.

## 8. What would settle the open questions

1. Field-tilt series of the xy loop about two axes on two or more re-cut and re-contacted crystals (settles I-1). **Smallest set for the Critical findings: 1 and 2.**
2. A low-noise M∥c loop with a remanence bound, compared with the 0.25 μB per formula unit implied by aligned canting (I-2).
3. Hexagonal against orthorhombic and coplanar against canted fits with Rw, independent RMC runs, and mPDF below TN2.
4. Joint sampling of all mPDF parameters with a long-range coplanar term.
5. DFT with canting and distortion separately, cell stated, compared with 12 Ω^-1 cm^-1.
6. Recalibrated 295 K lattice constants; data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: finite hysteretic signal in the xy geometry | established |
| B-02: σyx is intrinsic | not established |
| B-13: enhanced σzx and σyz | established in part |
| B-06: anomalous Hall response vanishes below TN2 | established |
| D-01: correlated orthorhombic distortions | established in part |
| D-06: non-coplanar Mn moments | established in part |
| E-01: DFT gives finite σyx for the distorted, canted cell | established |
| E-04: correlated disorder activates the forbidden component | not established |
| E-05: long-range order must cooperate | not established |
| E-06: correlated disorder as a transport degree of freedom | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition Mn3.002Sn | 1 | Supported |  | Medium |
| A-02 | Average structure P63/mmc | 1 | Supported |  | High |
| A-03 | Bond lengths 2.77 and 2.95 Å | 1 | Partially Supported | Minor | Medium |
| A-04 | Breathing larger than in B-type samples | 2 | Contradicted | Major | High |
| A-05 | k = 0 order below 440 K | 1 | Supported |  | High |
| A-06 | Incommensurate order below 280 K | 1 | Supported |  | High |
| A-07 | Conical structure at 5 K | 2 | Supported |  | Medium |
| A-08 | First 5 K structure report | 2 | Supported |  | Low |
| A-09 | Lattice anomalies at TN1 and TN2 | 2 | Supported |  | Medium |
| A-10 | Refined lattice parameters at 295 and 220 K | 1 | Contradicted | Minor | Medium |
| A-11 | Magnetization anomaly at TN2 | 1 | Supported |  | High |
| B-01 | Finite hysteretic Hall signal in the xy geometry | 3 | Supported |  | Medium |
| B-02 | The xy signal is intrinsic, not an artifact | 3 | Unsupported | Critical | High |
| B-03 | Size relative to other components | 1 | Partially Supported | Minor | High |
| B-04 | σzx nearly twice earlier values | 2 | Contradicted | Major | High |
| B-05 | Narrow hysteresis of σzx and σyz | 1 | Supported |  | High |
| B-06 | AHE vanishes below TN2 | 2 | Supported |  | Medium |
| B-07 | Largest ρH, lowest carrier density | 2 | Partially Supported | Minor | Medium |
| B-08 | Hall signal not proportional to M | 2 | Supported |  | Medium |
| B-09 | Distinct from earlier zero ρAF_xy | 2 | Supported |  | High |
| B-10 | Coercivity of 0.8 T | 2 | Supported |  | High |
| B-11 | Distinct origin of σyx | 2 | Unsupported | Major | Medium |
| B-12 | Earlier B-type measurements | 1 | Partially Supported | Cosmetic | Medium |
| B-13 | Enhanced σzx and σyz | 2 | Partially Supported | Major | Medium |
| C-01 | DFT symmetry for the average structure | 1 | Supported |  | High |
| C-02 | Field rotation activates σyz | 1 | Supported |  | High |
| C-03 | Larger values due to chemical potential shift | 2 | Unsupported | Major | Medium |
| C-04 | Average symmetry forbids hysteretic σyx | 1 | Supported |  | High |
| C-05 | Three components have distinct origins | 2 | Partially Supported | Minor | High |
| D-01 | Local orthorhombic distortion from RMC | 2 | Partially Supported | Major | Medium |
| D-02 | Distortion persists across TN2 | 2 | Unsupported | Major | Medium |
| D-03 | Partial PDFs rule out overlap artifacts | 2 | Unsupported | Major | Medium |
| D-04 | Out-of-plane canting needed to fit mPDF | 2 | Unsupported | Major | High |
| D-05 | Correlation length 8.8 Å with long-range order | 2 | Unsupported | Major | Medium |
| D-06 | Canting excluded from zero at 95% | 2 | Partially Supported | Major | Medium |
| E-01 | DFT: distortion plus canting gives σyx | 2 | Supported |  | Medium |
| E-02 | σzx and σyz preserved | 2 | Partially Supported | Minor | Medium |
| E-03 | Evidence for correlated disorder | 2 | Partially Supported | Minor | Medium |
| E-04 | Correlated disorder activates a forbidden tensor component | 3 | Unsupported | Critical | Medium |
| E-05 | Disappearance shows cooperation with long-range order | 3 | Unsupported | Critical | High |
| E-06 | Correlated disorder as a new transport degree of freedom | 3 | Unsupported | Critical | High |
| E-07 | Breathing as origin of noncoplanarity | 2 | Unsupported | Minor | Medium |
| E-08 | Stoichiometry reorganizes local distortions | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ikhlas et al., Nat. Phys. 13, 1085 (2017) | full_text | confirmed |
| C-002 | Kuroda et al., Nat. Mater. 16, 1090 (2017) | full_text | corrected |
| C-003 | Nakatsuji et al., Nature 527, 212 (2015) | abstract | confirmed |
| C-004 | Li et al., Nat. Commun. 14, 1642 (2023) | full_text | confirmed |
| C-005 | Zhang et al., Phys. Rev. B 95, 075128 (2017) | full_text | confirmed |
| C-006 | Park et al., npj Quantum Mater. 3, 63 (2018) | full_text | confirmed |
| C-007 | Sung et al., Appl. Phys. Lett. 112, 132406 (2018) | full_text | confirmed |
| C-008 | Liu and Balents, Phys. Rev. Lett. 119, 087202 (2017) | full_text | confirmed |
| C-009 | Chen et al., Phys. Rev. Research 6, L032016 (2024) | full_text | confirmed |
| C-010 | Wang et al., arXiv:2306.04312 (2023) | full_text | confirmed |
| C-011 | Li et al., Phys. Rev. Lett. 119, 056601 (2017) | full_text | confirmed |
| C-012 | Yano et al., J. Chem. Phys. 160, 184708 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- Reference [20] and [38] were read as abstracts only; [26] was not opened. Published versions of [12], [18], [23], [27], [28], [31], [34], [37] were not opened; arXiv versions were read.
- Background references were checked for record only.
- The 300 K σ values attributed to [18] were read from its figure.
- No raw data were available; values read from plots carry the stated reading uncertainty.
- The tilt and c-axis-moment estimates are this review's calculations with the assumptions stated, not measurements.
- The checklist benchmarks for the technique-specific items are unverified judgement.
