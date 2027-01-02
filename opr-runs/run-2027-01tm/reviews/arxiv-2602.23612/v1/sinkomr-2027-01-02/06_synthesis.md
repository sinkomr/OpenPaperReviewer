# Review of "Interface-Enhanced Superconductivity in Ultrathin TiN Proximitized by Topological Insulators"

| | |
|---|---|
| Paper | arXiv:2602.23612v1 (published as doi:10.1021/acsnano.5c20630, not read) |
| Notices on the paper | none found on the arXiv page or the DOI record; publisher page not readable |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Bi2Te3 or Bi2Se3 grown on 4 nm TiN raises Tc by up to about 0.6 K, attributes this to charge transfer through an interfacial BiTe/BiSe bilayer, and reports 2D, Pauli-limited superconductivity. The measured curves do show covered pieces with higher Tc than the bare piece from the same batch. What is not established is why: the samples are single pieces, the processing of the bare references is not stated, the controls do not isolate the bilayer or strain, the Dirac-point data do not track Tc clearly (I-3), and the critical-field analysis has an ordinary alternative (I-6). No finding is Critical: each headline claim survives in a narrower form.

**In plain language.** Putting a topological insulator on a very thin superconductor made it superconduct at a slightly higher temperature in the samples shown. That is an interesting observation. The proposed explanation is possible but has not been tested in a way that rules out simpler ones.

## 2. What the paper establishes

- Ordered, sharp interfaces with a distinct bilayer appear in the imaged samples (A-01, A-02).
- 4 nm TiN from this process superconducts with a sharp transition (B-01), and it is two-dimensional on the scale of its coherence length (E-05).
- In the measured pieces, 12 nm Bi2Te3 gives 4.84 K against 4.26 K bare (B-03). A damaged interface lowers Tc (B-05). A 70 nm film is unchanged (B-07). A 140 nm Se overlayer leaves Tc unchanged while Bi2Se3 raises it (B-09), which is a useful control.
- The coherence length from perpendicular fields falls as Tc rises (E-02), and the DFT model shows Bi-to-N charge rearrangement (D-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The size and cause of the Tc rise are not pinned down (B-02, B-04, B-15, F-05)

Each condition is one piece against one bare piece. Bare 4 nm films give 3.47, 3.81, 4.22 and 4.26 K in different batches (Fig. 2), more than the 0.4 to 0.6 K effect; comparisons are within a batch, but the within-batch scatter is not given. The 8 nm Bi2Te3 difference is 0.06 K. The methods do not say that the bare films had the 700 °C anneal, or how long they were in air. A change in oxidation, disorder or stoichiometry of the TiN could raise Tc without a proximity mechanism. In support of the effect: it recurs in separate batches, and the Se cap does not produce it. A Bi2Se3-capped NbN film behaved conventionally at mid-transition [C-008], a different system. Resolution: replicates with matched references and sheet resistance.

#### I-2: The controls do not show that the bilayer is needed (B-06, B-14)

The damaged-interface sample changes the whole interface by an undescribed procedure. The 70 nm TiN film (Tc 5.36 K) cannot reveal a surface layer with Tc near 4.9 K, because the higher-Tc bulk shorts it; a thickness average would give only 0.6 K × 4/70 ≈ 0.03 K. The Se-capped sample differs in Bi content and growth, not only topology. None of the three isolates the bilayer. Resolution: a sharp interface without a bilayer, and a trivial chalcogenide grown the same way.

#### I-3: The Dirac point and Tc do not clearly correlate (C-06)

Only 8, 12 and 24 nm have both. Dirac point: -0.25, -0.22, -0.265 eV. Tc: 4.32, 4.84, 4.70 K. From 8 to 24 nm the Dirac point moves 15 meV deeper while Tc rises 0.38 K. Both are extremal at 12 nm; that is the extent of the agreement.

#### I-4: Charge transfer as the explanation is weakly supported (C-07, F-04)

The change is measured at a surface up to 24 nm from the interface; interfacial charge should be screened within a few nanometres (an inference that depends on a screening length the paper does not give). The thinnest film has the deepest Dirac point, which is not what donation to TiN would suggest. The authors' earlier paper named defect reduction as an alternative for a Dirac-point position on TiN [C-001]. The InP control could not be read. A contribution from charge transfer remains possible.

#### I-5: The calculations do not show the bilayer is critical (D-05)

No Bi2Te3 calculation without the bilayer is compared, and the Bi2Se3 model omits it yet is said to keep the charge transfer.

#### I-6: The critical-field data do not establish a 3D-2D crossover, Pauli limiting or unconventional physics (E-03, E-04, E-06)

Eq. 2 with the quoted 7.8 and 8.8 T gives a thickness near 9 nm, not 4 nm. A thin film tilted by about 5.5 to 6° from parallel reproduces all the parallel-field points (rms 0.2 to 0.25 T, one free angle) with no 3D regime or Pauli term; the paper gives no alignment accuracy. This does not prove a tilt; angle-dependent data would decide. The Pauli agreement uses square-root fits extrapolated from T/Tc ≥ 0.37. The fall in coherence length is what the Tc change alone predicts: Hc2(0)/Tc is 0.314 to 0.324 T/K for all four samples.

#### I-7: Air stability is shown for thick films, not 4 nm (F-01)

The stability tests opened [C-001, C-002] concern much thicker TiN, and the abstract of ref. 32, on 2 to 10 nm films, reports no ageing test [C-009]. The paper's own 4 nm films survive air exposure before MBE with sharp transitions, which supports a narrower statement than "extraordinary" stability.

## 4. Minor and cosmetic points

- "No degradation of superconductivity" at 4 nm is contradicted by the paper's own data: 70 nm TiN has Tc 5.36 K, 4 nm films 3.47 to 4.26 K (thick films elsewhere 5.42 to 5.48 K [C-002, C-003]). The conclusions claim only sharp transitions, which holds (B-16).
- The 70 nm null result is expected from shunting, which p. 4 itself notes, so it does not support the structural explanation (B-08).
- The Se control does not show that topology matters; the paper's wording is hedged (B-10).
- The two controls cannot exclude strain, since neither has the epitaxial interface; the direct strain data (B-11, B-12) are in supplementary figures that were not available (B-13).
- Fig. 4f shows about a fivefold larger Ti 3d DOS for the heterostructure with no statement of atoms or normalization (D-03).
- The Dirac point does not saturate at 24 nm; it reverses after 12 nm (C-01).
- The Bi2Se3 rise is not monotonic: 8 nm lies below 4 nm (B-17).
- Perpendicular Hc2(0) values are linear extrapolations (E-01).
- The preprint by the authors of ref. 45 puts the surface-state onset at 2 QL and covers only up to 5 QL (C-02, C-04).
- The 12-24 nm resemblance is one pair of samples (C-05); the surface-shift argument needs a screening length (C-08).
- Net charge transfer is not quantified (D-01); U values support correlation, not coupling strength (F-02); the U_eff/W proposal has no data (F-03).
- Supplement-only items: A-03, A-04, B-11, B-12, C-03, D-04; stated supercells could not be reconciled with under 5 % strain (D-06).
- Fig. 1c is labelled Bi2Te3/TiN but captioned Bi2Se3/TiN; the Fig. 5 caption assigns the dashed and solid lines to (b) instead of (c); a sentence is repeated on p. 7; refs 24 and 27 are the same paper.

## 6. References

Ref. 12 supports its use. Refs 37, 38 and 39 support narrower statements than drawn from them (thick-film stability; correlation rather than pairing strength). Ref. 45 and ref. 48 could not be opened; for ref. 45 a related preprint was used. One uncited study of a TI-capped nitride is relevant [C-008].

## 7. Methods

Same-batch comparisons, sharp transitions, STEM imaging and an Se-cap control are strengths. Gaps: replication and reference matching; controls that isolate one factor; uncertainties on Tc and Dirac energies; DFT settings and normalization; field alignment; data deposition.

## 8. What would settle the open questions

No Critical findings; the first three would decide the main ones.

1. Several pieces per condition with identically processed bare references, with sheet resistance and Hall data (I-1).
2. Angle-dependent parallel-field measurements (I-6).
3. A sharp interface without bilayer, and a trivial chalcogenide overlayer (I-2).
4. Lattice parameters with uncertainties (B-12, B-13).
5. Core-level or interface-sensitive spectroscopy against thickness, Tc on the same pieces (I-3, I-4).
6. DFT with and without bilayer, with SOC, Bader charges and per-atom DOS (I-5).
7. Ageing of a bare 4 nm film (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: cubic bilayer at the interface | established |
| B-01: sharp 4.3 K transition at 4 nm | established |
| B-02: Bi2Te3 raises Tc | established in part |
| B-04: Bi2Se3 raises Tc | established in part |
| B-14: enhancement only with bilayer interfaces | established in part |
| B-15: distinct from normal-metal proximity | established in part |
| C-06: clear Dirac-point correlation | established in part |
| D-05: calculations show the bilayer is critical | established in part |
| F-01: air-stable TiN | established in part |
| F-04: charge transfer a likely contributor | established in part |
| F-05: tunable platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cubic BiTe/BiSe bilayer | 2 | Supported | — | Medium |
| A-02 | Sharp interfaces | 1 | Supported | — | Medium |
| A-03 | Epitaxy from XRD, LEED | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | TiN roughness | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Sharp 4.3 K transition at 4 nm | 1 | Supported | — | High |
| B-16 | No degradation at 4 nm | 2 | Contradicted | Minor | High |
| B-02 | Bi2Te3 raises Tc | 3 | Partially Supported | Major | Medium |
| B-03 | 4.9 K at 12 nm | 2 | Supported | — | High |
| B-04 | Bi2Se3 raises Tc by about 0.5 K | 3 | Partially Supported | Major | Medium |
| B-17 | Gradual rise from 4 to 24 nm | 1 | Contradicted | Minor | High |
| B-05 | Damaged interface lowers Tc | 2 | Supported | — | Medium |
| B-06 | Bilayer is critical | 3 | Unsupported | Major | High |
| B-07 | 70 nm film unchanged | 1 | Supported | — | High |
| B-08 | Why thick film shows nothing | 2 | Unsupported | Minor | High |
| B-09 | Se does not raise Tc | 2 | Supported | — | High |
| B-10 | TI layer essential | 2 | Partially Supported | Minor | High |
| B-11 | XRD peak unchanged | 1 | Cannot Evaluate | Minor | High |
| B-12 | Strain negligible | 2 | Cannot Evaluate | Minor | Medium |
| B-13 | Controls exclude strain | 2 | Unsupported | Minor | High |
| B-14 | Only with bilayer interfaces | 3 | Partially Supported | Major | High |
| B-15 | Unlike normal-metal proximity | 3 | Partially Supported | Major | Medium |
| C-01 | Dirac point saturates at 24 nm | 1 | Contradicted | Minor | High |
| C-02 | Crossover at 3 nm | 1 | Partially Supported | Minor | Medium |
| C-03 | InP control shifts less | 2 | Cannot Evaluate | Minor | High |
| C-04 | Si films shift much under 100 meV | 1 | Partially Supported | Minor | Medium |
| C-05 | 12-24 nm downturn like Tc | 2 | Partially Supported | Minor | High |
| C-06 | Clear Dirac-Tc correlation | 2 | Partially Supported | Major | High |
| C-07 | Charge transfer over defects | 2 | Unsupported | Major | Medium |
| C-08 | Transfer appears at surface | 2 | Partially Supported | Minor | Medium |
| D-01 | Transfer mainly at BiTe-TiN | 2 | Partially Supported | Minor | Medium |
| D-02 | Bi donates to N | 1 | Supported | — | Medium |
| D-03 | Enhanced interfacial DOS | 2 | Unsupported | Minor | Medium |
| D-04 | Work-function driving force | 1 | Cannot Evaluate | Minor | High |
| D-05 | Calculations show bilayer is critical | 2 | Partially Supported | Major | High |
| D-06 | Model strain below 5 % | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Perpendicular Hc2 | 1 | Partially Supported | Minor | Medium |
| E-02 | Coherence length falls | 1 | Supported | — | High |
| E-06 | Fall signals new mechanism | 3 | Unsupported | Major | High |
| E-03 | 3D-to-2D crossover | 3 | Unsupported | Major | Medium |
| E-04 | Pauli-limited | 3 | Unsupported | Major | Medium |
| E-05 | 2D superconductivity | 1 | Supported | — | Medium |
| F-01 | Air-stable TiN | 1 | Partially Supported | Major | Medium |
| F-02 | Large U in TiN | 2 | Partially Supported | Minor | High |
| F-03 | U and W reconstruction | 2 | Unsupported | Minor | High |
| F-04 | Charge transfer likely contributes | 2 | Partially Supported | Major | Medium |
| F-05 | Tunable platform | 2 | Partially Supported | Major | Medium |
| F-06 | SC side unexplored | 1 | Supported | — | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xie et al., Resilient Growth of a Highly Crystalline Topological Insulator-Superconductor Heterostructure Enabled by an Ex Situ Nitride Film, ACS Appl. Mater. Interfaces 16, 34386 (2024) | full_text | confirmed |
| C-002 | Guo et al., High resistance of superconducting TiN thin films against environmental attacks, Mater. Horiz. 11, 5972 (2024) | full_text | confirmed |
| C-003 | Bi et al., Momentum-Resolved Electronic Structures and Strong Electronic Correlations in Graphene-like Nitride Superconductors, Nano Lett. 24, 7451 (2024) | full_text | confirmed |
| C-004 | Yi et al., Crossover from Ising- to Rashba-type superconductivity in epitaxial Bi2Se3/monolayer NbSe2 heterostructures, Nat. Mater. 21, 1366 (2022) | full_text | confirmed |
| C-005 | Li et al., Growth dynamics and thickness-dependent electronic structure of topological insulator Bi2Te3 thin films on Si, preprint arXiv:0912.5054 (2009) | full_text | confirmed |
| C-006 | Li et al., Intrinsic Topological Insulator Bi2Te3 Thin Films on Si and Their Thickness Limit, Adv. Mater. 22, 4002 (2010) | metadata | unverified |
| C-007 | Ruggiero, Barbee, Beasley, Superconductivity in Quasi-Two-Dimensional Layered Composites, Phys. Rev. Lett. 45, 1299 (1980) | metadata | unverified |
| C-008 | Koren et al., Proximity effects at the interface of a superconductor and a topological insulator in NbN-Bi2Se3 thin film bilayers, preprint arXiv:1409.2975 | full_text | confirmed |
| C-009 | Ho et al., Ultrathin TiN Epitaxial Films as Transparent Conductive Electrodes, ACS Appl. Mater. Interfaces 14, 16839 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary material (Figs. S1-S17) was not obtained: arXiv has no ancillary files, the publisher refused automated fetching (403), and the figshare host is blocked in this session.
- The published ACS Nano version was not read.
- Refs 45 and 48 were not opened; refs 37, 38, 39 and 12 were read as preprints. Ref. 32 was read as an abstract only; refs 29-31, 41, 42, 46 and 47 were checked for records only.
- Plot values were read from rendered figures; the tilt-model fit inherits that reading error.
- Raw data were not available.
