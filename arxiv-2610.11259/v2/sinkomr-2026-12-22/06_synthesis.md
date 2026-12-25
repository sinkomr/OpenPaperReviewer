# Review of "High-Efficiency and Large Supercurrent Rectification with Superconducting Coil"

| | |
|---|---|
| Paper | arXiv:2610.11259v2 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper winds Sn10-Pb90 solder wire into coils and shows that an axial applied field makes the DC critical current differ strongly between current directions at 4.2 K. The effect is well shown: it vanishes at zero field, swaps polarity with winding direction, and reaches 79% with ΔIc = 140 A (coil #2, 500 Oe) and 84% with ΔIc = 125 A (coil #3, 530 Oe), which recompute from the voltage-current curves. What is weaker is what surrounds those numbers. The record claim rests on a single value within about two points of an uncited earlier report; the field model does not describe a screening superconductor; and no alternating current is rectified. The two coils agree up to 500 Oe but not above it, although the text calls them comparable at all fields.

**In plain language.** A coil of superconducting solder can carry much more current one way than the other when placed in a suitable magnetic field. That is clearly measured. The highest efficiency comes from a field range where the two test coils do not behave the same. Whether the device is useful as a rectifier in power equipment has not been tested.

## 2. What the paper establishes

- A field-compensation diode effect in coils, with zero-field null and chirality reversal (A-01, C-10).
- Coil #1 follows the ideal linear model to 250 Oe (B-01, B-04); its lead quench is located by separate taps (B-02).
- The headline η and ΔIc values as single measurements (C-01, C-02).
- A far higher η than the one large-current tape device plotted, at a much lower temperature (E-03).
- No earlier device with both η > 60% and ΔIc > 100 A was found in a limited search (E-01).
- The ideal formulae, Hc, the lead-part improvement in high-field reach and the simple extrapolation (A-02, A-03, D-02, D-03, D-04, C-05, C-09).

Showing the full V-I curves at several fields for all coils lets a reader recompute the results.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Record-high" efficiency is not established (E-02)

The record rests on one 84% value without an uncertainty. Golod and Krasnov (Nat. Commun. 13, 3658, 2022; not cited) report DC nonreciprocity that can reach an order of magnitude [C-002], about η = 82% for a ratio of 10, which is also above the 79% of coil #2 that the paper calls a record. The second coil gives 75% at the 530 Oe of the 84% value (Fig. S6e). The narrower statement, among the highest DC values and above those the paper plots, holds.

#### I-2: The field model does not show the mechanism (D-01)

The inner-edge contour fits coil #1, but Fig. S4e shows no screening enhancement of the applied field although µr = 1e-5 is stated. A perfectly screening calculation by the reviewer gives 2.16 Hext at the wire surface and Ic0 = 64 A (measured 84 A), and the surface cannot stay everywhere below Hc above about 264 Oe at zero current or 330 Oe at any current (measured: current to 550 Oe). Flux must therefore enter the wire, and the fit is an effective description. Coils #2 and #3 are not modelled. A model with flux penetration tested against straight-wire Ic(H) would resolve it.

#### I-3: Practical rectification is untested (E-04, E-05)

No permanent magnet, alternating current, load, recovery or loss measurement is reported, and coil #2 loses ΔIc from about 141 to 87 A between 500 and 510 Oe. The devices are candidates worth testing; suitability and usefulness for power electronics are not shown. A half-wave rectification test with a magnet bias would address this.

## 4. Minor and cosmetic points

- The coils are not "comparable at all fields" (C-03). They agree to 500 Oe (ΔIc 140 against 147 A there), but ΔIc is 58 against 125 A at 530 Oe and 34 against 83 A at 550 Oe (Figs. S6e,f, S7e,f). The 84% value is therefore not reproduced by the second coil.
- Zero coil voltage up to the lead quench current gives only a lower bound below the value already measured, not a rising Ic+ (B-03).
- "Largest Ic+ at ~500 Oe ... η = 79% and 84%": coil #3 is at 77% at 500 Oe; 84% is at 530 Oe (C-07).
- Ic+ above 500 Oe collapses rather than "moderates" (C-06); no taps show that leads and joints stay superconducting (C-08).
- Chirality cannot be separated from coil-to-coil variation with one coil each (C-04).
- The turn-number design rule is untested (E-06).
- The 15%/181 A and multilayer benchmarks could not be checked (E-07, E-08).
- ρ(Cu) = 0.01 nΩ m would need a residual resistivity ratio near 1700; the negligible-heating conclusion still holds.
- The DOIs printed for refs. 17 and 18 are exchanged; ref. 31 repeats an author name.
- In coil #3 plots the trace labelled I+ is the smaller one, against the stated convention Ic+ > |Ic-|.
- "Figure 3b" in the FEM text should be S4b; the S4 caption's "Figure 1c" should be 1d.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. 26 supports the lead-wire comparison and straight-wire values (abstract and part of the text read). Ref. 32 reports η of about 75% under microsecond pulses. Ref. 12 supports 65% with EuS. Ref. 18 confirms a magnet-biased tape diode with ΔIc above 150 A but its abstract does not give 15% or 181 A. Ref. 17's abstract does not give the values cited. Ref. 29 could not be read.

## 7. Methods

Sound: four-probe V-I shown, zero-field null, chirality reversal, a diagnostic lead tap on coil #1. Gaps: no repeats or uncertainties; field history and sweep order unstated; measured coil dimensions, field calibration and alignment unreported; no joint taps on coils #2 and #3; data on request only.

## 8. What would settle the open questions

1. Several coils of both hands, repeated sweeps at 480-550 Oe in 5 Oe steps, with field, angle, history and joint taps recorded (C-03, C-08).
2. An AC rectification test with dissipation and recovery (I-3).
3. A comparison table with inclusion rules and uncertainties on η (I-1).
4. A field model with flux penetration, checked against straight-wire data (I-2).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: coil concept gives a large diode effect | established |
| C-01: coil #2, 79% and 140 A | established |
| C-02: coil #3, 84% and 125 A | established |
| C-10: large Ic+ enhancement by cancellation | established |
| E-01: first with η > 60% and ΔIc > 100 A | established |
| E-02: record DC efficiency | established in part |
| E-03: large η gain among large-ΔIc devices | established |
| E-05: useful for power electronics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | coil diode concept | 2 | Supported | none | High |
| A-02 | ideal formulae | 1 | Supported | none | High |
| A-03 | Hc = 570 Oe | 1 | Supported | none | Medium |
| B-01 | coil #1 at 250 Oe | 2 | Supported | none | High |
| B-02 | lead quench | 1 | Supported | none | High |
| B-03 | Ic+ kept rising | 1 | Unsupported | Minor | High |
| B-04 | linear Ic(H), coil #1 | 1 | Supported | none | High |
| C-01 | coil #2 79%, 140 A | 2 | Supported | none | Medium |
| C-02 | coil #3 84%, 125 A | 2 | Supported | none | Medium |
| C-03 | coils comparable | 2 | Contradicted | Minor | High |
| C-04 | chirality no effect | 2 | Partially Supported | Minor | Medium |
| C-05 | small branch linear | 1 | Supported | none | High |
| C-06 | large branch moderation | 2 | Partially Supported | Minor | High |
| C-07 | largest Ic+ and η | 1 | Contradicted | Minor | High |
| C-08 | no outside quench | 2 | Partially Supported | Minor | Medium |
| C-09 | Cu heating negligible | 1 | Supported | none | Medium |
| C-10 | Ic+ enhancement | 2 | Supported | none | High |
| D-01 | inner-edge field limit | 2 | Partially Supported | Major | Medium |
| D-02 | model matches data | 2 | Supported | none | Medium |
| D-03 | centre matches solenoid | 1 | Supported | none | High |
| D-04 | higher above 250 Oe | 1 | Supported | none | Medium |
| E-01 | first >60% and >100 A | 2 | Supported | none | Low |
| E-02 | record efficiency | 3 | Partially Supported | Major | Medium |
| E-03 | gain at large ΔIc | 2 | Supported | none | Medium |
| E-04 | practical suitability | 2 | Unsupported | Major | High |
| E-05 | useful for electronics | 2 | Partially Supported | Major | Medium |
| E-06 | turn-number rule | 1 | Partially Supported | Minor | Medium |
| E-07 | tape diode benchmark | 1 | Cannot Evaluate | Minor | Medium |
| E-08 | multilayer benchmark | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hinlopen et al., arXiv:2604.26631 | abstract | confirmed |
| C-002 | Golod and Krasnov, Nat. Commun. 13, 3658 (2022) | full_text | confirmed |
| C-003 | Ichikawa et al., Jpn. J. Appl. Phys. 65, 100904 (2026) | full_text | confirmed |
| C-004 | Brooks et al., Appl. Phys. Lett. 126, 082601 (2025) | abstract | confirmed |
| C-005 | Hou et al., Phys. Rev. Lett. 131, 027001 (2023) | abstract | confirmed |
| C-006 | Mizuno et al., IEEE Trans. Appl. Supercond. 32, 6601005 (2022) | abstract | unverified |
| C-007 | Heringhaus and Painter, Mater. Lett. 57, 787 (2002) | metadata | unverified |

## Appendix C: Limits of this review

- Refs. 17, 18, 29, Wang et al. (ref. 16) and Livingston (ref. 24) were not read in full; several publisher sites were unreachable.
- Golod and Krasnov and ref. 26 were read only in part.
- The priority and record searches were limited web searches.
- Values from Fig. 3 carry about ±2 A reading uncertainty.
- The reviewer's screening calculation is axisymmetric, neglects the helical pitch and cannot treat flux penetration.
- No raw data were available.
