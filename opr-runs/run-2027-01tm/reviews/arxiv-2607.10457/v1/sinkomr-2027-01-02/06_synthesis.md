# Review of "Chiral, Electronically Decoupled Layers of 1T'-WS2 Topological Insulator via Neutral-Molecule Intercalation"

| | |
|---|---|
| Paper | arXiv:2607.10457v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that neutral amines intercalate bulk 2M-WS2, that the layers move apart to 1-4 nm and restack, that superconductivity and metallic transport disappear and that chiral amines give an optically active product. The synthesis and the structural change are well supported. One headline statement is not: that the insulating state has an activation gap matching the isolated monolayer. Another, that intercalation realises monolayer-like topological-insulator physics, holds only as a synthetic route to separated layers that calculation predicts to be topological. The main reason is that the transport data are not activated, no topological property is measured, and single-layer 1T′-WS2 has been reported superconducting and semimetallic, including in a paper that this one cites.

**In plain language.** The authors slid organic molecules between the sheets of a superconducting crystal, and the pictures and X-ray data show the sheets moving apart while keeping their structure. Afterwards the crystal no longer superconducts and conducts less well when cold. That does not yet show it has become the special insulator predicted for a single sheet. The handed molecules do make the material respond differently to left and right circular light, though how much of that is light scattering was not tested.

## 2. What the paper establishes

- Intercalation of several neutral amines into 2M-WS2 with the W zigzag chains retained (A-01, B-01), with amine contents that recompute from the TGA data (A-02).
- A large increase of interlayer spacing and a change of stacking from β ≈ 114° to ≈ 93°, consistent between diffraction and STEM (A-03, B-02, B-03).
- No reduction of W visible by XPS (A-06).
- Pristine crystals are metallic with Tc 8.7 K (C-01); every intercalated sample has dR/dT < 0 and no superconductivity above 2 K (C-02).
- Handedness-dependent CD in R- and S-intercalated dispersions, absent for racemic and achiral guests (E-01, E-02), and chiral intercalation in bulk crystals (F-04).
- Calculations give a gapped model superlattice with Z2 = 1 per layer (D-01, D-02, D-03), as a model result.
- The intercalation challenges the expectation of inertness for group VIB dichalcogenides (F-01), and exfoliated flakes reach single-layer step heights (F-05).

The pairing of enantiomer, racemate and achiral guests, and the de-intercalation experiment, are well chosen controls.

## 3. Main problems

### 3.1 Critical

#### I-1: The insulating state is not shown to be the monolayer's gapped state (C-04, C-03, C-08)

The activation energy (21 meV for R-MBA) is taken from 200-300 K, where the plotted R changes by only about 1.34 times; 21 meV would give 1.50, and 1.34 corresponds to about 15 meV (the fit, Fig. S23, was not supplied). Continued to low temperature, 21 meV would give R(20 K)/R(300 K) of order 10⁵ (e^11.4), whereas Fig. 4a shows about 4. Across samples R(2 K)/R(300 K) is only 4 to 200, and the two enantiomers differ by a factor of two (ED Fig. 3a). Doubling 20-50 meV gives 40-100 meV, compared with a calculated, not measured, 93-124 meV. No isolated-monolayer gap is measured. Reference [9] of the paper reports that single-layer 1T′-WS2 superconducts at 5.7 K and describes it as semimetallic [C-002]; [C-004] repeats that the exfoliated monolayer was reported metallic. Disorder in a semimetal, or hopping between faulted regions, could give such curves. Resistivity on several crystals, a reduced-activation-energy analysis and a spectroscopic gap on both the intercalate and a monolayer would resolve it.

### 3.2 Major

#### I-2: Topological-insulator physics is calculated, not realised in any measurement (F-03)

The title and last abstract sentence present the superlattices as a route to monolayer-like topological-insulator physics. The evidence for topology is a Z2 index for an NH3 model. No edge state, edge conduction or bulk gap is measured, and one host was studied. What stands is narrower: a chemical route to separated 1T′ layers that calculation predicts to retain the monolayer's topology, which is how the conclusion (p. 12, "according to DFT") puts it. Scanning tunnelling spectroscopy of step edges, or nonlocal transport on exfoliated flakes, would test the rest.

#### I-3: Decoupling and reversibility are shown more narrowly than stated (C-07, C-05)

Spacing and loss of bulk superconductivity are shown. That the insulation arises because the layers have become unperturbed monolayers is not: disorder or a carrier-density change is not excluded, and decoupled monolayers would, on the reports above, be expected to superconduct. The "reversible metal-insulator" switch has no resistance measurement on a de-intercalated crystal; recovery is shown by X-ray diffraction and by about 46 % of the original shielding signal. Carrier density by Hall effect, ARPES or anisotropy, and R(T) through the full cycle on one crystal would settle it.

#### I-4: The CD is not separated from scattering, so its assignment to WS2 transitions is incomplete (E-03, E-04)

Mirror spectra and a null racemate show that the signal follows handedness. The paper also points to the line shape, which resembles that of ligand-capped quantum dots; above about 300 nm, however, neither enantiomer changes sign, and resemblance is not a measurement. The controls do not exclude differential scattering by chiral flakes or aggregates, which would pass them, and a CD instrument records extinction including scattering [C-007]. The signal rises to 13-21 mdeg at 800 nm where the absorption is smooth and falling. A scattering-sensitive CD measurement and a concentration series would decide.

![CD spectra of intercalated dispersions and absorption](figures/fig6bc.png)

*What to look at: the CD grows toward 800 nm while the absorption (dashed, right panel) stays smooth. From Fig. 6b, c of J. Xie et al., arXiv:2607.10457v1; cropped.*

## 4. Minor and cosmetic points

- A-09: The text reports a red shift of the mode near 120 cm⁻¹; the plotted features move up to 131-139 cm⁻¹, and the cited Raman study reports a blue shift on thinning (117.1 to 125.5 cm⁻¹) [C-003]. Corrected, the data could support decoupling.
- A-08: The DSC stability and defect argument is confounded: the guest leaves over the same range as the peak, and heating rates differ (10 and 20 °C/min).
- A-04: Not all phases are single phases (HexA mixed staging; minor single-layer domains in R-MBA 0.47).
- A-05, A-07, D-04: Evidence is in supplementary figures that were not supplied.
- A-10: The 2M phase returns with broader peaks.
- B-04, B-05: Selected-area reflection conditions cannot distinguish P21/m from P21, and a crystal with ordered R molecules cannot be centrosymmetric (the paper speaks of the inorganic layers); the inversion-centre statement needs SHG or CBED.
- C-06: No thickness of the surviving superconducting regions is measured.
- C-09: The introduction omits that monolayers were reported metallic and superconducting.
- E-05: σ-donation is not probed directly.
- F-02: The paper itself reports prior potassium-ion use of 2M-WS2 (p. 9) [C-010].
- F-06: Uniform surface potential does not identify the surface termination.
- Also: the abstract gives 0.5 nm for a spacing the text gives as 5.9 Å (see A-03). The magnetic susceptibility axis (about -72 emu/(Oe mol)) is 28 times the perfect-diamagnet value for WS2 without a large demagnetisation factor; check units, mass and geometry (methods Topic 3).

## 6. References

[5], [12], [23], [34] support the uses checked ([12], [34], [5] read as preprints; [23] as abstract). [40] (abstract) reports potassium-ion storage in a layered WS2 compound without naming the polymorph. [9] supports the stability context but reports the opposite of an insulating monolayer (abstract). [10], cited for a Raman red shift, reports a blue shift (full text). [16], cited with [5] for a predicted insulating monolayer, could not be judged from its abstract, which concerns superconductivity.

## 7. Methods

Diffraction and microscopy support the spacing, angle and W sublattice but not the space group. Transport establishes the sign of dR/dT only. Magnetometry is a sound yes/no test with an unexplained absolute scale. TGA arithmetic reproduces; DSC comparison is confounded. CD controls are good but do not address scattering. DFT is a clearly stated proxy model. No data or code statement and no sample numbers are given.

## 8. What would settle the open questions

1. Resistivity, Hall and reduced-activation-energy analysis on several intercalated crystals, and R(T) before, after intercalation and after reversal. (Smallest set for I-1, with item 2.)
2. STS or optical gap on the intercalate and on an isolated monolayer, and an edge-state measurement (I-1, I-2).
3. CD with scattering correction and composition after sonication (I-4).
4. SHG or CBED for the inversion centre; release of supplementary figures and CIFs.
5. Equal-rate TGA/DSC; magnetometry masses and geometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: intercalation with 1T′ layers preserved | established |
| A-03: spacing expansion and restacking | established |
| C-02: intercalates insulating by dR/dT, no superconductivity | established |
| C-07: layers electronically decoupled | established in part |
| C-05: reversible superconducting metal to insulator | established in part |
| C-04: gap matches the isolated monolayer | not established |
| D-03: DFT Z2 retained | established |
| E-04: CD induced in WS2 transitions | established in part |
| F-01: challenges group VIB inertness | established |
| F-03: route to monolayer-like topological-insulator physics | established in part |
| F-04: chiral superlattices in bulk crystals | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Intercalation with layers preserved | 2 | Supported | none | High |
| A-02 | Amine content | 1 | Supported | none | High |
| A-03 | Spacing expansion and restacking | 2 | Supported | none | High |
| A-04 | Single phases | 1 | Partially Supported | Minor | High |
| A-05 | Refinements support models | 1 | Cannot Evaluate | Minor | High |
| A-06 | No charge transfer in XPS | 1 | Supported | none | Medium |
| A-07 | Guest molecules intact (IR) | 1 | Cannot Evaluate | Minor | High |
| A-08 | DSC: stability and few defects | 2 | Unsupported | Minor | High |
| A-09 | Raman red shift | 2 | Contradicted | Minor | High |
| A-10 | De-intercalation restores 2M | 1 | Partially Supported | Minor | High |
| B-01 | 1T' framework intact | 2 | Supported | none | High |
| B-02 | Beta angle and c shift | 2 | Supported | none | High |
| B-03 | Layers aligned above one another | 2 | Supported | none | Medium |
| B-04 | Symmetry P21/m | 2 | Partially Supported | Minor | High |
| B-05 | Centrosymmetric layers after chiral intercalation | 2 | Unsupported | Minor | High |
| C-01 | Parent is metallic superconductor | 1 | Supported | none | High |
| C-02 | Intercalates insulating, no SC | 2 | Supported | none | High |
| C-03 | Activation energies vs DFT gap | 2 | Unsupported | Major | High |
| C-04 | Gap matches isolated monolayer | 3 | Unsupported | Critical | High |
| C-05 | Reversible metal-insulator switching | 2 | Partially Supported | Major | High |
| C-06 | SC survives in few misaligned layers | 2 | Unsupported | Minor | High |
| C-07 | Insulation from electronic decoupling | 2 | Partially Supported | Major | Medium |
| C-08 | Matches predicted monolayer ground state | 3 | Unsupported | Major | Medium |
| C-09 | Monolayer insulating nature not yet established | 1 | Partially Supported | Minor | Medium |
| D-01 | Monolayer gapped, bilayer metallic | 1 | Supported | none | High |
| D-02 | Model superlattice gapped | 1 | Supported | none | High |
| D-03 | Z2 retained | 1 | Supported | none | Medium |
| D-04 | R-MBA model and charge transfer | 1 | Cannot Evaluate | Minor | High |
| E-01 | Free amine CD below 280 nm | 1 | Supported | none | High |
| E-02 | CD of dispersions with controls | 2 | Supported | none | High |
| E-03 | CD not from scattering or LD | 2 | Unsupported | Major | High |
| E-04 | CD induced in WS2 transitions | 2 | Partially Supported | Major | Medium |
| E-05 | Sigma donation | 2 | Unsupported | Minor | Medium |
| F-01 | Challenges VIB inertness | 2 | Supported | none | Medium |
| F-02 | 2M-WS2 intercalation unexplored | 1 | Partially Supported | Minor | Medium |
| F-03 | General route to monolayer-like TI physics | 3 | Partially Supported | Major | Medium |
| F-04 | Chiral superlattices in bulk crystals | 2 | Supported | none | High |
| F-05 | Exfoliation to monolayers | 1 | Supported | none | Medium |
| F-06 | WS2-terminated surfaces (KPFM) | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Qian et al. 2014, doi:10.1126/science.1256815 | full_text (preprint) | confirmed |
| C-002 | Lai et al. 2021, doi:10.1038/s41563-021-00971-y | abstract | confirmed |
| C-003 | Liu et al. 2024, doi:10.1038/s41467-024-45676-3 | full_text | confirmed |
| C-004 | Song et al. 2023, doi:10.1126/sciadv.add6167 | full_text (preprint) | confirmed |
| C-005 | Xu et al. 2023, doi:10.1002/adma.202300227 | full_text (preprint) | confirmed |
| C-006 | Zhang et al. 2023, doi:10.1038/s41567-022-01812-8 | abstract | unverified |
| C-007 | Hao et al. 2026, arXiv:2605.28458 | full_text | confirmed |
| C-008 | Schölzel et al. 2026, arXiv:2604.24653 | full_text | confirmed |
| C-009 | Bian et al. 2022, doi:10.1002/advs.202201063 | abstract | confirmed |
| C-010 | Mao et al. 2019, doi:10.1039/c9ra07718a | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary figures and tables (Table S1, Figs. S2-S27) were not available; no ancillary files and no published version were found.
- Reference [9] was read as its abstract only: the repository copy was blocked by the network policy. The Critical finding I-1 rests on the paper's data first; the monolayer counter-report should be checked in full, including doping and disorder in those flakes.
- [5], [12], [34] were read as preprints, in the relevant passages. [16], [23] and [40] as abstracts. The TaS2 literature was not opened.
- The International Tables could not be reached; the P21 versus P21/m point rests on standard crystallography and the paper's own statement of the extinction rule.
- Core-checklist benchmark sources were not opened and no finding rests on them. Transport and susceptibility-bound criteria are reviewer judgement and textbook magnetostatics.
- No raw data were available; plot values were read by eye from 300 dpi crops.
