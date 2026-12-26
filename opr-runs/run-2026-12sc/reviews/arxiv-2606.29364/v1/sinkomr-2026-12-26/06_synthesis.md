# Review of "Self-resonance effects for intrinsic Josephson junctions in Nd2-xCexCuO4 films"

| | |
|---|---|
| Paper | arXiv:2606.29364v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the voltage Uy across a Hall bridge of an Nd2-xCexCuO4 film with the c axis in plane, in fields of 3 to 9 T, and argues that oscillations in Uy(j) are Fiske steps of a large stack of intrinsic Josephson junctions. The data show a resistive state with irregular point-to-point structure. They do not show that the structure is periodic, that it consists of voltage steps, or that it involves a Josephson resonance. The most important reason: the five "periods" are 0.51 mA divided by 4, 6, 8, 10 and 12, on records about 0.5 mA long, with no noise test. Separately, the conversion of current periods to voltages does not agree with the paper's own voltage plots at 3 to 4 T.

**In plain language.** The authors look for a regular rhythm in a voltage as they raise the current. The wiggles are real points on a graph, but nothing shows they repeat regularly or are more than noise. The calculation that links them to a quantum effect in stacked superconducting layers has inconsistencies.

## 2. What the paper establishes

- The sample geometry is clearly defined, with j along the layers and B in the layers and normal to the substrate (A-01, A-02).
- A leakage current across the layers from tilt or inhomogeneity is a reasonable possibility (C-01).
- The single-junction and stack resonance formulas are standard and correctly stated (F-01, F-02).
- A stack 800 um deep along c contains far more than 1e4 layers (D-06).
- The Bi-2212 comparison velocity follows from its stated parameters (D-02).
- Raw, unaveraged points are shown at low field, which made an independent check possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The periodicity is not established (B-03, B-04, B-05)

Each spectrum comes from one trace of about 31 points. The reported periods (Table 2) are 4.25, 5.1, 6.4, 8.5 and 12.7 x1e-5 A, which match 0.51 mA / 12, 10, 8, 6 and 4. Each listed value is within 4% of the reciprocal of a frequency on the grid of the Fig. A4 insets (step 2.04 mA^-1), so some match inset maxima, for example 12.7 and 5.1 for j- at -3 T. But the tabulated list does not follow from the example spectra: the highest j- peak is omitted, and the 3 T row gives j+ only the 12.7 value (7.9 mA^-1), where the j+ inset at -3 T has no maximum. No peak rule or threshold is given. In the review's test of the -3 T points, neither j- (p = 0.47 to 0.96) nor j+ (p = 0.08 to 0.80) is distinguished from white noise, and the strongest j+ component is at a period not in the list (05_methods.md, Topic 3). The test covers -3 T only and looks for a single component, so it does not rule out weak periodicity. Repeated sweeps with fine current steps, and spectra for every trace against a noise null, would resolve it.

#### I-2: The voltage axis and the Fiske-step identification do not hold (C-03, E-01, E-02)

The voltage across the layers is the measured Uy. The paper instead uses UH = Ryx j with Ryx = 15 ohm (Table 4). That gives 8.8 mV at 0.59 mA, while Fig. 4b shows at most 0.91 mV at -3 T. Uy/j runs from about 1.5 ohm at -3 T to 70 ohm at -9 T (Figs. 3, 4), so periods fixed in current are not fixed in measured voltage, whereas Fiske steps sit at field-independent voltages [C-002]. At 3 T the whole measured voltage (below 1 mV) is comparable with, or smaller than, the periods 0.64 to 1.9 mV of Table 4. Velocity-matching theory [C-001] puts the strongest resonances at mode numbers of several thousand, far above what these voltages reach. No control, field-modulation or repeat test is made, so the ac Josephson effect is not shown. A direct c-axis I-V on a short, patterned stack showing steps at fixed voltage with amplitude oscillating in B would resolve it.

The authors could reply that only the Hall part of Uy, an odd function of B, is meant. At 3 T that would need |Uy(+3 T)| of about 17 to 19 mV; Fig. 4a, read as +B, shows 0.25 mV. Their own 60% symmetric share also limits UH to about 0.4 to 4.9 mV at -3 to -4 T, against 8.8 mV from Table 4's resistance. At 4.5 T and above this bound does not exclude 15 ohm, but the dc voltage across the layers is still Uy, not its Hall part.

#### I-3: Mode set and phase locking (D-03, E-03)

Three velocities, three harmonics and an ad hoc "superluminal" mode are fitted to five numbers. Their ratios to the smallest are 3, 2, 1.5, 1.2 and 1, which follow from the divisors in I-1. The dispersion relation has no n = 0 mode; c0 is the velocity of its middle mode, not a second fundamental [C-001]. Phase locking of thousands of junctions is inferred only from the shortness of this list.

### 3.2 Major

#### I-4: Junction number, resistance and velocities (C-04, D-05, D-01, A-05)

Eq. (12) with Table 4 and the stated velocities gives Neff = 2.3e3 to 2.5e3, not 1e4. The penetration depth lambda_ab = 25 nm is about ten times below a measured 2725 Å for this compound [C-004] (a fit its authors call imperfect) and about 300 nm used elsewhere [C-005]; with 250 nm the velocities drop tenfold and Neff becomes 2.4e4. The single Ryx is incompatible with the plotted voltages at 3 to 4 T (I-2).

#### I-5: Literature comparison (E-05)

The stated agreement with mesa experiments rests on the unproven mode set, and one cited experiment reports a large variety of modes [C-001].

## 4. Minor and cosmetic points

- A-03: vortex motion along c gives a field along x, not along the measured y. The Fiske argument needs motion along the layers driven by the leakage current, which the paper invokes elsewhere (App. 1), so this is a correction of the description.
- A-04: lambda_J = 100 um; gamma*s gives 11 nm [C-006]. A definition based on an unreported critical current density is possible.
- B-01: no curve below 3 T is shown.
- B-02: jump amplitude is smaller at 9 T than at 4.5 and 5 T.
- B-06: Table 3 and Fig. 5 disagree at 3, 3.5 and 4 T.
- B-07: the inverse transform shows computational consistency only; it does not verify the periods.
- C-02: the 60% symmetric share rests on an unavailable reference [C-010].
- D-04: the superluminal label is tentative.
- E-04: no Ux(j) data support the sensitivity statement.
- F-04: Katterwe et al. report many modes, not only the lowest [C-001].
- F-05 (cosmetic): Table 5 reference numbers are offset; [34] is missing. References [8]/[16], [9]/[14]/[24] and [23]/[26] are duplicates.
- gamma is 18 from lambda_c/lambda_ab but 20 from rho_c/rho_ab = 400.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Katterwe et al. [C-001] support the mode formulas but not a single-lowest-mode summary. Kim et al. [C-003] and Latyshev et al. [C-002] support their uses. Krasnov 1999 [C-007] and Sakai [C-008] were read as abstracts and support narrower statements. Krasnov 2001 [C-009] and the authors' Russian-language reference [32] [C-010] could not be read; [31] was not obtained.

## 7. Methods

Geometry is sound and raw points are partly shown. Gaps: no repeats, noise floor or control (Topic 2); FFT resolution, background and peak rule (Topic 3); inconsistent voltage conversion (Topic 4); no data or code (Topic 5).

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 and 2.

1. Repeated sweeps at each field with current steps at least ten times finer; spectra against a noise null.
2. Uy at +B and -B plotted against j; test whether structure sits at fixed measured voltage.
3. Controls: above Tc, B tilted out of plane, B = 0.
4. Field dependence of step amplitude at fixed voltage.
5. A short patterned stack with a known number of junctions.
6. A sourced lambda_ab and the Ryx(B) data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: clearly defined oscillations | established in part |
| B-04: five discrete periods | not established |
| B-05: periods independent of field | not established |
| D-03: limited set of resonant modes | not established |
| E-01: the oscillations are Fiske steps | not established |
| E-02: manifestation of ac Josephson effect | not established |
| E-03: phase-locked state | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample description | 1 | Supported | none | Medium |
| A-02 | Measurement geometry | 1 | Supported | none | High |
| A-03 | Direction of vortex motion | 2 | Unsupported | Minor | Medium |
| A-04 | Josephson penetration depth | 1 | Contradicted | Minor | Medium |
| A-05 | In-plane penetration depth | 2 | Contradicted | Major | Medium |
| B-01 | Onset of voltage with field | 1 | Cannot Evaluate | Minor | Medium |
| B-02 | Jump amplitude versus field | 2 | Contradicted | Minor | High |
| B-03 | Clearly defined oscillations | 2 | Partially Supported | Major | Medium |
| B-04 | Five discrete periods | 2 | Unsupported | Critical | High |
| B-05 | Field independence of the periods | 2 | Unsupported | Critical | High |
| B-06 | Fig. 5 reproduces Table 3 | 1 | Contradicted | Minor | High |
| B-07 | Self-consistency by inverse transform | 1 | Partially Supported | Minor | High |
| C-01 | Origin of interlayer current | 1 | Supported | none | Medium |
| C-02 | Symmetric share of the voltage | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Uy(j) read as a Josephson I-V curve | 3 | Unsupported | Critical | High |
| C-04 | Conversion of current periods to voltage | 2 | Contradicted | Major | Medium |
| D-01 | Swihart velocities of the film | 2 | Partially Supported | Major | High |
| D-02 | Bi-2212 comparison velocity | 1 | Supported | none | Medium |
| D-03 | Limited set of resonant modes | 3 | Unsupported | Critical | High |
| D-04 | Superluminal attribution | 3 | Unsupported | Minor | High |
| D-05 | Effective junction number | 3 | Contradicted | Major | High |
| D-06 | Total junction number | 1 | Supported | none | Medium |
| E-01 | Oscillations are Fiske steps | 3 | Unsupported | Critical | High |
| E-02 | Manifestation of the ac Josephson effect | 3 | Unsupported | Critical | High |
| E-03 | Phase-locked state | 3 | Unsupported | Critical | High |
| E-04 | Sensitivity of the method | 2 | Unsupported | Minor | High |
| E-05 | Agreement with theory and mesa experiments | 2 | Unsupported | Major | Medium |
| F-01 | Single-junction resonance voltages | 1 | Supported | none | High |
| F-02 | Stack mode velocities and step voltages | 1 | Supported | none | High |
| F-03 | Lowest mode in Bi-2212 experiments | 1 | Supported | none | Medium |
| F-04 | General result of the listed experiments | 2 | Contradicted | Minor | Medium |
| F-05 | Table of earlier experiments | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Katterwe | full_text | confirmed |
| C-002 | Latyshev | full_text | confirmed |
| C-003 | Kim et al. | full_text | confirmed |
| C-004 | Kokales | full_text | confirmed |
| C-005 | Charikova | full_text | confirmed |
| C-006 | Petukhova | full_text | confirmed |
| C-007 | Krasnov | abstract | confirmed |
| C-008 | Sakai | abstract | confirmed |
| C-009 | Krasnov | metadata | unverified |
| C-010 | Charikova | none | unverified |

## Appendix C: Limits of this review

- References [31] and [32] (Russian; one in press) were not available; Ryx and the 60% share rest on them.
- [22] gave no readable text; [18] and [27] were read as abstracts; [19] and [29] were not opened; [2]-[5], [9]-[11], [14], [16], [24]-[26] were not checked.
- Preprint versions were read for [21], [28] and [33].
- No raw data are available; values were read or digitised from the figures, and the noise test covers only -3 T and looks for a single component.
- That Fig. 4a shows positive field is an inference: the paper does not label its sign.
- How the listed periods were extracted is unknown; the 0.51 mA relation is arithmetic, a 0.51 mA record behind it a hypothesis.
