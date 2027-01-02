# Review of "Fabrication of high-quality topological insulator nanodevices from bulk-insulating air-sensitive Sb-Bi2Se3"

| | |
|---|---|
| Paper | arXiv:2607.01439v1 |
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

The paper reports that fabricating Sb-substituted Bi2Se3 (SBS) devices without resist baking keeps the material's quality. The Hall-bar part largely holds in a narrower form: baked devices have higher sheet density and lower mobility than unbaked ones, and unbaked devices can be gated to a few 1e12 cm^-2. It does not show that the low density of the crystal is preserved: at zero gate densities remain about 7 to 100 times above the estimate for an undegraded 10–30 nm flake (about 2 to 18 times if 60 nm), and the nanowire's density is not reported. The weakest part is the quantum oscillations. The period bar drawn as "expected from the Hall density" is 6 to 12 times the calculated period (I-2), and a re-analysis of the plotted nanowire trace does not give the quoted 1.73 T^-1 as its dominant frequency (I-3). No finding is Critical.

**In plain language.** Heating this material during chip-making appears to damage it, and skipping the heating step helps. The devices are still noticeably less clean than the starting crystal. The wavy signals offered as signs of quantum behaviour are not yet convincing.

## 2. What the paper establishes

- The characterized crystal has a low bulk density near 1e17 cm^-3, with Hall and quantum-oscillation values agreeing (A-01).
- Higher baking temperature goes with higher sheet density and lower mobility in Hall bars (C-02).
- Unbaked Hall bars have about 1e13 cm^-2 at zero gate, or 2-3e12 in a second batch, and are strongly gate-tunable (D-01, D-02, D-05, D-08).
- In single-device tests, capped flakes had higher mobility than the uncapped one, and resist capping performed about as well as hBN (B-01, B-03).
- The etched nanowire shows a clear zero-field resistance dip consistent with antilocalization (E-02).
- The room-temperature process is described with doses and development times, and raw nanowire data are shown beside the symmetrized data.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Preservation of low carrier density is shown only relative to baked devices (C-01, A-02)

Non-baked Hall bars have 0.2-1.1e13 cm^-2 at zero gate (Figs. 2a, S5a). The crystal density times 10-30 nm is 1-3e11 cm^-2. Even for 60 nm flakes, the thickness assumed for the nanowire, the excess is about 2 to 18 times. No flake was measured before processing and no nanowire density is given. Separately, the crystal is a low-density conductor, not an insulator: its resistivity is metallic and it shows bulk Shubnikov-de Haas (SdH) oscillations (Fig. S1), and comparable Bi2Se3 densities place the Fermi level in the conduction band [C-001]. A thickness series of Hall bars and a nanowire Hall measurement would resolve the first point.

#### I-2: Shubnikov-de Haas identification is not supported (D-10, D-11)

The high-field features in Fig. 2d show no repeating period. For n = 5.3e12 cm^-2, delta(1/B) = g e/(h n) is 0.0046 T^-1 (non-degenerate) or 0.0091 T^-1 (spin-degenerate). The bar labelled as the expected period spans 0.056 T^-1, which corresponds to 4-9e11 cm^-2. The text's "coarse agreement" therefore does not hold as drawn.

![Fig. 2d inset with the period bar](figures/fig2d_inset.png)

*What to look at: the blue bar, 0.100 to 0.156 T^-1, against a calculated period of 0.005-0.009 T^-1. From Fig. 2d of Dang et al., arXiv:2607.01439v1; cropped.*

#### I-3: The nanowire oscillation, its period and what follows from it (E-01, E-04, E-05, E-06)

The plotted symmetrized trace (Fig. S8b), digitized and differentiated from 2 to 13 T, gives its largest Fourier peak near 0.65 T^-1 for every window tried; 1.73 T^-1 reaches at most about half of it. The outlier rule and filter window are not given, so the processing could not be repeated exactly; across 960 spectra of the symmetrized data with varied choices, 1.73 T^-1 was never the largest peak (at most 0.47 of it). A second derivative of the raw -B branch alone would put 1.72 first, which is not the processing the caption describes; the authors can check what was transformed. The area match further assumes a 60 nm thickness that was not measured, against 10-30 nm assumed for flakes elsewhere. The symmetrized plot is even in B by construction; the raw +B and -B branches correlate at 0.38. No gate-dependent phase is measured, so Dirac sub-bands are not distinguished from other causes [C-006, C-008]. Deposited data, spectra over processing choices, a measured cross-section and a gate map would settle this.

![Spectrum recomputed from the digitized Fig. S8b](figures/s8b_spectrum.png)

*What to look at: the peak at 0.65 T^-1 against the quoted 1.73 T^-1. Computed by this review from a digitization of Fig. S8b of Dang et al., arXiv:2607.01439v1 (redrawn; not the authors' data file).*

#### I-4: Surface-dominated transport, band-gap tuning and nanowire quality are inferred without a discriminating measurement (D-06, E-07, F-01, F-02)

A monotonic gate curve and a single-carrier Hall density do not separate surface from bulk or accumulation-layer conduction. The gated Hall density does fall below the surface-state density at the conduction-band edge, about 1e13 cm^-2 [C-007, C-002], so low bulk population near the gated surface is plausible. For the nanowire no density, mobility or coherence length is reported, so the statement that the wire "does not introduce significant additional disorder or dephasing" has no measured basis. Thickness scaling, dual gating and a coherence-length comparison with a control wire would address it.

## 4. Minor and cosmetic points

- A-03: Ref. [15] studies Bi2Se3 without Sb [C-001].
- A-04: the covered and uncovered annealing flakes start 2.6 times apart in density.
- B-02: SiNx lowered the density by 28%; "do not help to reduce the density significantly" holds for ALD.
- B-04: n3D times thickness gives 1-3e11 cm^-2, not 1e11-1e12.
- B-05: the capping factor of 2-3 rests on one device per method (Table I), while four non-baked devices span a factor of 5; the baking effect has replicated support (C-02). Replicates with measured thickness would settle the ranking.
- C-03, C-04: a threshold at room temperature and the ranking of heat as the main cause are not resolved.
- C-05: Se evaporation is an untested hypothesis, as the paper words it.
- D-03: Table I's "VG = -100 V" row matches device 2 at -110 V.
- D-04: gated densities are still well above the target.
- D-07: the cited work also uses electrolyte gating, and oxide-capped grown ribbons reached 2e11 cm^-2 [C-002, C-005].
- D-09: devices 3 and 4 do not have higher mobility at 0 V.
- E-03: a monotonic gate curve is weak evidence for surface transport in the nanowire; the paper calls it first evidence and does not carry it into its conclusions.
- D-12: cannot be judged; Ref. [39] was not read [C-004].
- Fig. 2d gives R(B=0) about 720 ohm at -100 V where Fig. 2c gives about 522 ohm for the same device (noted under D-05).
- The low-mobility bulk channel is 1332 cm^2/Vs in the text and 1232 in Fig. S1c.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Refs. [35] and [37] support their use, as do [17], [32] and [43]. Refs. [15], [29], [30] and [42] support their use in part. Ref. [39] could not be read. Ref. [35] also contains a PMMA baking-temperature series on Bi2Se3 films that bears on the baking result.

## 7. Methods

Sound: bulk Hall and SdH agree; Hall slopes reproduce the tabulated densities; the limit of single-carrier analysis is stated; raw nanowire data are shown. Gaps: no flake or wire thickness; single devices for the capping comparison; processing parameters for both oscillation analyses are incomplete; no data or code statement.

## 8. What would settle the open questions

1. Deposit the magnetoresistance traces and analysis code; show the nanowire spectrum across processing choices and for +B and -B separately.
2. State the density, degeneracy and formula behind the SdH bar.
3. Measure the nanowire cross-section and a gate-field map.
4. Report Hall-bar thicknesses and replicate devices per capping method.
5. Give a nanowire density or coherence length against a control wire.

No item is needed to resolve a Critical finding, since there is none.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Very low bulk density in non-compensated SBS | established |
| A-02: "Bulk-insulating" SBS | established in part |
| C-01: Room-temperature protocol preserves the low density | established in part |
| C-02: Density rises and mobility falls with baking temperature | established |
| D-05: Large gate tunability | established |
| D-06: Fermi level tuned into the bulk gap | established in part |
| E-01: Quantum interference oscillations in the nanowire | established in part |
| E-02: Low-field dip as antilocalization | established |
| F-01: Surface-transport-dominated devices realized | established in part |
| F-02: Viable route to high-quality nanodevices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Very low bulk density in non-compensated SBS | 1 | Supported | none | High |
| A-02 | "Bulk-insulating" SBS | 1 | Partially Supported | Major | High |
| A-03 | Bulk values against previous reports | 1 | Partially Supported | Minor | High |
| A-04 | PMMA suppresses bulk annealing damage | 2 | Partially Supported | Minor | Medium |
| B-01 | Capping and mobility | 1 | Supported | none | Medium |
| B-02 | ALD and SiNx do not lower density | 1 | Partially Supported | Minor | Medium |
| B-03 | PMMA similar to hBN | 1 | Supported | none | Medium |
| B-04 | Target sheet density | 1 | Partially Supported | Minor | High |
| B-05 | Factors of 2–3 from capping and 2 from no baking | 2 | Partially Supported | Minor | Medium |
| C-01 | Room-temperature protocol preserves the low density | 2 | Partially Supported | Major | High |
| C-02 | Density rises and mobility falls with baking temperature | 2 | Supported | none | Medium |
| C-03 | No heating above room temperature | 2 | Partially Supported | Minor | Medium |
| C-04 | Heat as the main contributor | 2 | Partially Supported | Minor | Medium |
| C-05 | Se evaporation mechanism | 2 | Unsupported | Minor | High |
| D-01 | Density at zero gate | 1 | Supported | none | High |
| D-02 | Density under negative gate | 1 | Supported | none | High |
| D-03 | Table I gate row | 1 | Contradicted | Minor | High |
| D-04 | Approaching the target density | 1 | Partially Supported | Minor | High |
| D-05 | Large gate tunability | 1 | Supported | none | High |
| D-06 | Fermi level tuned into the bulk gap | 2 | Partially Supported | Major | Medium |
| D-07 | F4TCNQ as the usual route | 1 | Partially Supported | Minor | Medium |
| D-08 | Mobility above other capping methods | 1 | Supported | none | High |
| D-09 | Devices 3 and 4 | 1 | Partially Supported | Minor | High |
| D-10 | Onset of SdH oscillations | 2 | Unsupported | Major | High |
| D-11 | SdH period agrees with the Hall density | 2 | Contradicted | Major | High |
| D-12 | SdH rarely seen in Hall bars | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Quantum interference oscillations in the nanowire | 2 | Partially Supported | Major | Medium |
| E-02 | Low-field dip as antilocalization | 1 | Supported | none | Medium |
| E-03 | Surface-transport-dominated nanowire | 2 | Unsupported | Minor | High |
| E-04 | Dominant 1.73 T^-1 frequency | 2 | Contradicted | Major | Medium |
| E-05 | AB area matches the geometric area | 2 | Unsupported | Major | High |
| E-06 | Dirac sub-bands and preserved topology | 2 | Unsupported | Major | High |
| E-07 | No significant added disorder or dephasing | 2 | Unsupported | Major | High |
| F-01 | Surface-transport-dominated devices realized | 2 | Partially Supported | Major | Medium |
| F-02 | Viable route to high-quality nanodevices | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Analytis et al., PRB 81, 205407 | full_text | confirmed |
| C-002 | Hong et al., Nat. Commun. 3, 757 | full_text | confirmed |
| C-003 | Salehi et al., APL Mater. 3, 091101 | full_text | confirmed |
| C-004 | Qu et al., JLTP 170, 397 | none | unverified |
| C-005 | Kim et al., Nat. Phys. 8, 459 | full_text | confirmed |
| C-006 | Cho et al., Nat. Commun. 6, 7634 | full_text | confirmed |
| C-007 | Kim et al., Nat. Commun. 4, 2040 | full_text | confirmed |
| C-008 | Münning et al., Nat. Commun. 12, 1038 | full_text | confirmed |
| C-009 | Kim et al., ACS Nano 14, 14118 | full_text | confirmed |
| C-010 | Analytis et al., Nat. Phys. 6, 960 | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. [39] was not located or read.
- All other sources were read as arXiv preprints; published versions were not opened.
- Background references without identifiers were not checked.
- The Fourier re-analysis uses digitized figure pixels, not the measured data, and an assumed processing chain.
- The Fig. 2d inset residual was not re-derived from data.
- No raw data or code were available.
