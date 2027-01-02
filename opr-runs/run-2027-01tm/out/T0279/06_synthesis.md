# Review of "Observation of sequential quantum oscillations induced by mini-Landau bands in a three-dimensional Dirac semiconductor"

| | |
|---|---|
| Paper | arXiv:2602.20998v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports fine oscillations riding on the quantum-limit oscillations of flux-grown ZrTe5, with four frequencies up to 161 T, a mass near 2 m_e, and a link to sub-unity magic-angle dips and field-induced mini-Landau bands. Temperature-dependent fine structure at tilted field below 9 T in one crystal (W049) is shown, as are the main magic-angle dips. The headline numbers and the mechanism are not established. The F4 points are labelled with a crystal that was not measured to the fields they occupy and do not match the features marked in the other crystal; the 2 m_e fit predicts no signal at 8 K where the plotted trace still oscillates; several high-field feature sets are not periodic in 1/B; and the claimed correlation with magic-angle dips is not demonstrated.

**In plain language.** The authors see small wiggles in the electrical resistance of a crystal in a strong magnetic field and propose that they reveal a new kind of quantum oscillation. Some wiggles are real and change with temperature. The evidence that they repeat in the regular way such oscillations should, that the carriers are extremely heavy, and that a hidden superstructure causes them does not yet hold up.

## 2. What the paper establishes

- Fine structure on the W049 curves at 70 deg below 9 T that disappears far faster on warming than the main oscillations (B-01 in part, B-06), and that is not seen for rotation in the ba plane (B-07).
- A periodicity in 1/B of about 24 T in W049 (C-02, F2), with weaker support for 8 T.
- Faint structure in the raw low-field W049 curve at the fields of the extracted oscillations (B-02 in part), and a fitted mass well above that of the main series below 8 T (D-03, D-04 in part).
- Sharp, field-independent magic-angle dips near multiples of c/b in flux crystals (E-10, E-02 in part), absent in the one CVT crystal shown (E-11).
- The comparison samples in the supplement (S167, W054, further flux crystals) and the worked example of background subtraction make several points checkable.
- Sample characterization and the quantum-limit estimate (A-01, A-04), and the argument against a Hofstadter origin (C-05, F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The F4 frequency and the 2.1 % figure (C-04)

Figs. 3d and 3e carry the label W049. The caption of Fig. 3c (S74) says it shows the additional frequency, so the points may come from S74; that would not remove the mismatch. Four of five F4 points in Fig. 3d lie at 1/B = 0.032-0.050 1/T (20-31 T). Supplementary Fig. 2 gives W049 a maximum of 18 T; the 35 T data are from S74. In Fig. 3c (S74, 80 deg) the marked F4 features are at 0.0388, 0.0417, 0.0453, 0.0498, spaced 0.0029-0.0045, while the fan points are spaced 0.006. Fig. 3e gives F4 at 90 deg, where Fig. 3c marks none. As shown, the 161 T value cannot be traced to data. The extremum list, sample and temperature behind these points would resolve it.

#### I-2: The effective mass of about 2 m_e (D-01)

The fit itself reproduces (2.04 m_e at 29.6 T), but it spans 0.5-1.5 K and a 30 % amplitude drop. At that mass the 8 K amplitude should be about 0.09 uOhm cm. The 8 K trace of Fig. 1h has an amplitude of about 6-7 uOhm cm between 25 and 31 T. Either the mass is about 0.7 m_e or the background residue is a large fraction of the fitted signal. The features are also not periodic in 1/B (I-5).

![S74 subtracted traces at theta = 0, 0.3-8 K](figures/fig1h.png)

*What to look at: the red 8 K trace between 25 and 33 T, and the unequal 1/B spacing of the dashed lines (13.65, 17.84, 23.16, 29.04 T). From Fig. 1h of Wang et al., arXiv:2602.20998v1; cropped and resized.*

#### I-3: Correlation with magic-angle dips and mini-Landau bands (E-07)

The link rests on both effects occurring in W049, neither the mini-oscillations nor the dip series in S167, and a common 25 K scale. No strength correlation is plotted, the temperature argument holds for one of two fraction dips (I-6), and the text states that how mini-bands would give the four frequencies is unknown. A sample series or a quantitative model would be needed.

#### I-4: Exotic oscillations beyond known mechanisms (F-03)

Background residue from a high-order polynomial, including residue of the non-1/B main series of the companion work that the paper subtracts [C-002], and noise are not excluded. The data come from one batch. What remains is unexplained fine structure, which does not carry the words "solid evidence" or "beyond currently available mechanisms".

### 3.2 Major

#### I-5: Periodicity, sequence and what depends on them (C-01, C-06, F-02)

At theta = 0 the peaks of Fig. 1h have 1/B spacings of 0.0172, 0.0129 and 0.0088 1/T and nearly equal spacing in B; the F4 diamonds at 80 deg are also even in B. The companion paper [C-002] reported oscillations evenly spaced in B in S74, which this paper treats as the main series; residue of it is not ruled out. Three of the four shaded ranges of Fig. 3d hold about one main period, the F3 range about half, and the ranges follow the hand-marked points. Periodicity in 1/B holds for some low-field W049 sets only. The Weiss-oscillation contrast rests on these two properties.

#### I-6: The temperature argument and the onset of 25 K (E-06)

The 2/5 dip has nearly vanished by 30 K, but the 3/10 dip keeps half its maximum depth there and is plotted to 70 K. Both fraction dips grow between 2 and 8 K while the mini-oscillation amplitude falls about five-fold. The coincidence of temperature scales is therefore partial.

![Integer and fraction dip depths against temperature](figures/fig4d.png)

*What to look at: the green 3/10 points beyond the 25 K band, against the red 2/5 points. From Fig. 4d of Wang et al., arXiv:2602.20998v1; cropped and resized.*

#### I-7: Sub-unity fractions and the superstructure (E-03, E-04, E-05, E-08, E-09)

Dips are clear near 21 and 40 deg and weak or invisible at the other marked angles; none are marked or comparably visible at the mirrored angles, although Cmcm symmetry [C-004] makes +theta and -theta equivalent; the companion work argues for lower symmetry at low temperature [C-002], which this paper neither invokes nor allows for in its c/b analysis. The seven values (one unlabelled) fit fifths and tenths no better than random positions. Other crystals show residual noise, as Supplementary Note 4 partly acknowledges. Weakness below 1 T is expected for any such dip and does not show a field-induced structure.

#### I-8: Heavy-mass interpretation (D-04, D-05)

The values above m_e and the "~2 me" argument rest on I-2. The low-field result survives: below 8 T the mini mass (0.16-0.2 m_e) is well above the main one. At 70 deg it is also above the bc-plane cyclotron masses of [C-001] (0.016 to 0.12 m_e, a denser sample), a comparison the paper does not make.

#### I-9: Reproducibility, raw-data evidence and the strength correlation (B-01, B-02, B-04, B-05, E-01)

The existence claim holds for W049 at 70 deg below 9 T, where the structure fades with temperature; a single phenomenon across all datasets is not shown. Both crystals used for the fine structure are labelled batch XD#040, and no second-batch data are shown. The raw W049 curve supports the low-field structure, but the raw S74 signal does not show the main high-field peaks. The strength correlation with the dips rests on one positive and one negative sample.

## 4. Minor and cosmetic points

- A-02: reference 13 rejects a Zeeman explanation for its oscillations.
- A-03: the expected insulator-metal transition is asserted without a calculation.
- B-03: nothing shows that R_2w is thermoelectric.
- C-02, C-03, C-07, C-08: no uncertainties; the Fig. 3d line through the origin has a slope near 85 T against the quoted 73.7 T.
- D-02: an LK factor has no onset temperature. D-03: holds at low field only.
- E-02: no visible dips at p/q = 3, 4, 5. E-12: novelty of the dip sequence not checkable here.
- Fig. 1d unit (Ohm cm for mOhm cm) and caption angle; Supplementary Note 3 title; no source-data file on arXiv.

## 6. References

Read in full (arXiv copies): refs. 13, 14, 15, 23, 24, 48, 50. Ref. 14 and ref. 24 bear directly on the findings [C-002, C-001]. Ref. 13 supports the existence of quantum-limit oscillations but not a Zeeman picture [C-003]. Ref. 15 proposes the Zeeman mechanism [C-005]. Refs. 48 and 50 support their general statements for other settings [C-006, C-007]. Ref. 44 could not be read [C-008, unverified], ref. 45 was not read.

## 7. Methods

Sound: three-step subtraction shown on an example; low-field temperature series; field-independent main AMR dips in several crystals. Gaps: no test of background or smoothing choices; no rule for marking extrema; narrow-range high-field mass fits; no symmetry check or angle uncertainty for the fraction assignment; one batch; no current or phase for the 2-omega signal; no uncertainties on frequencies.

## 8. What would settle the open questions

Smallest set for the Critical findings (1-3):

1. The extrema, sample, angle and temperature behind every point of Figs. 3d and 3e.
2. At 23-30 T, repeated sweeps from 0.3 to 10 K or higher, with the noise floor and the same extraction.
3. The extraction repeated with other backgrounds and no smoothing, on two batches, with fits against both 1/B and B.
4. Aligned AMR over 360 deg in a second crystal, with angle uncertainties.
5. Mini-oscillation amplitude and dip depth for the five crystals of Supplementary Fig. 8.
6. Posting the source data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: mini-oscillations exist | established in part |
| C-01: periodic in 1/B | established in part |
| C-04: F4 and 2.1 % of the zone | not established |
| C-06: locked to main oscillations | established in part |
| D-01: mass of about 2 m_e | not established |
| E-03: sub-unity fractions observed | established in part |
| E-07: correlation with mini-Landau bands | not established |
| F-03: beyond available mechanisms | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | quantum limit estimate | 1 | Supported | none | Medium |
| A-02 | Zeeman picture in earlier work | 1 | Partially Supported | Minor | High |
| A-03 | expected insulator-metal transition | 2 | Unsupported | Minor | Medium |
| A-04 | sample carrier density | 1 | Supported | none | Medium |
| B-01 | mini-oscillations exist | 2 | Partially Supported | Major | Medium |
| B-02 | raw data secure the observation | 2 | Partially Supported | Major | Medium |
| B-03 | second harmonic as probe | 2 | Unsupported | Minor | Medium |
| B-04 | reproduced across samples | 2 | Partially Supported | Major | Medium |
| B-05 | reproduced across batches | 2 | Unsupported | Major | High |
| B-06 | distinct temperature dependence | 1 | Supported | none | High |
| B-07 | bc plane only | 1 | Supported | none | Medium |
| C-01 | periodic in 1/B | 2 | Partially Supported | Major | High |
| C-02 | F1 and F2 values | 2 | Partially Supported | Minor | Medium |
| C-03 | F3 value | 2 | Partially Supported | Minor | Medium |
| C-04 | F4 and 2.1 % of the zone | 3 | Unsupported | Critical | Medium |
| C-05 | density comparison | 1 | Supported | none | Medium |
| C-06 | locked to main oscillations | 3 | Partially Supported | Major | Medium |
| C-07 | angle dependence of frequencies | 2 | Partially Supported | Minor | Medium |
| C-08 | three sequences at 9 T | 1 | Partially Supported | Minor | Medium |
| D-01 | mass of about 2 m_e | 3 | Unsupported | Critical | Medium |
| D-02 | onset temperature 25 K | 2 | Unsupported | Minor | High |
| D-03 | one order heavier | 2 | Partially Supported | Minor | Medium |
| D-04 | distinct origin above m_e | 3 | Partially Supported | Major | Medium |
| D-05 | mass shows exotic character | 3 | Unsupported | Major | Medium |
| E-01 | strength tracks AMRO | 2 | Unsupported | Major | High |
| E-02 | integer dips and c/b | 2 | Partially Supported | Minor | Medium |
| E-03 | sub-unity fractions observed | 3 | Partially Supported | Major | Medium |
| E-04 | one-fifth cascade | 3 | Unsupported | Major | High |
| E-05 | fractions reproduced in other samples | 2 | Unsupported | Major | High |
| E-06 | temperature link at 25 K | 3 | Partially Supported | Major | Medium |
| E-07 | correlation with mini-Landau bands | 3 | Unsupported | Critical | Medium |
| E-08 | five-fold superstructure | 3 | Unsupported | Major | High |
| E-09 | field-induced superstructure | 3 | Unsupported | Major | High |
| E-10 | field-independent dips | 1 | Supported | none | High |
| E-11 | absent in CVT samples | 1 | Supported | none | Medium |
| E-12 | first report of the sequence | 2 | Cannot Evaluate | Minor | Low |
| F-01 | not a Hofstadter butterfly | 2 | Supported | none | Medium |
| F-02 | differ from Weiss oscillations | 3 | Unsupported | Major | Medium |
| F-03 | beyond available mechanisms | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tang et al., Three-dimensional quantum Hall effect and metal-insulator transition in ZrTe5, Nature 569, 537 (2019) | full_text | confirmed |
| C-002 | Xing et al., Rashba-splitting-induced topological flat band detected by anomalous resistance oscillations beyond the quantum limit in ZrTe5, Nat. Commun. 15, 4407 (2024) | full_text | confirmed |
| C-003 | Wang et al., Discovery of log-periodic oscillations in ultraquantum topological materials, Sci. Adv. 4, eaau5096 (2018) | full_text | confirmed |
| C-004 | Weng, Dai, Fang, Transition-metal pentatelluride ZrTe5 and HfTe5: a paradigm for large-gap quantum spin Hall insulators, Phys. Rev. X 4, 011002 (2014) | full_text | confirmed |
| C-005 | Ribeiro et al., Reentrant Landau levels in a Dirac topological insulator, arXiv:2511.16806 (2025) | full_text | confirmed |
| C-006 | Cooper, Yakovenko, Interlayer Aharonov-Bohm interference in tilted magnetic fields in quasi-one-dimensional organic conductors, Phys. Rev. Lett. 96, 037001 (2006) | full_text | confirmed |
| C-007 | Gu, Torrens, Lian, Inevitable first order phase transitions in 3D quantum Hall systems, arXiv:2406.11976 (2024) | full_text | confirmed |
| C-008 | Mutch, Anomalous transport behavior in the vicinity of a topological phase transition in ZrTe5, PhD thesis, University of Washington (2021) | none | unverified |

## Appendix C: Limits of this review

- Values were read from the figure images embedded in the PDF; no source data were available.
- Published versions of the cited papers were not opened; arXiv copies were used, and findings that use refs. 14 and 24 rest on those preprints.
- Refs. 44 and 45 (theses) were not read; ref. 44's repository was blocked.
- Record identifiers for refs. 8, 32, 34, 47 did not resolve and were not pursued (background).
- Whether the theta = 0 structure is the same as the B-periodic series of ref. 14 cannot be decided from the two papers.
- The checklist items without a verified outside benchmark (P-12, P-13, P-16) are the review's judgement.
