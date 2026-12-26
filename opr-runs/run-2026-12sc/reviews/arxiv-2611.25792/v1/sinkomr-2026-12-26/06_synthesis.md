# Review of "Current-driven resistive switching in high-field heavy fermion metal UTe2"

| | |
|---|---|
| Paper | arXiv:2611.25792v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives focused-ion-beam microbars of UTe2 to tens of kA/cm² at 44 T and finds that the resistivity switches to a high state on both sides of the metamagnetic transition, with a threshold that rises on warming from 0.3 K to about 1.5 K. The switching itself is well documented on several devices. The step from that temperature trend to "not thermal" is incomplete: the argument assumes that cooling depends on temperature only, while the devices sit in liquid ³He, whose boiling behaviour depends on bath conditions. The intrinsic, electronic reading, and the commonality between the two magnetic states, therefore remain open. Separately, three stated numbers do not follow from the plotted or cited data: the 0.14 nΩ·cm bound in SC3, the 17 kA/cm² at which zero resistance is lost, and the 10⁻³ kA/cm² quoted for SC1 and SC2.

**In plain language.** Pushing a large current through tiny crystals makes their electrical resistance jump up. That observation holds. The paper argues the jump is not caused by the crystal simply heating up, but it has not ruled out a change in how the surrounding liquid helium cools the crystal. Some numbers also need correcting.

## 2. What the paper establishes

- A current-induced high-resistivity state in the field-polarized and paramagnetic regimes over a wide angle range (B-01, B-02, B-06, B-07), with further support in two more devices, including one with current along c (B-12).
- High-state resistivities of the same size as those near the metamagnetic end point (B-03).
- A threshold that rises on warming from 0.3 K to about 1.4–1.6 K and falls above, as the body states (C-03).
- The low-current phase diagram of the microbars (A-05, A-08), and a Jc*(θ) with a minimum a few degrees below the metamagnetic angle, robust to the threshold choice (B-14, B-15, B-16).
- A broad high-temperature regime above about 1.75 K (B-13), and a higher resistivity of the high state at base temperature (B-09).
- A finite superconducting critical current of order 10 kA/cm² in SC3 (D-03), and zero resistance within noise in the meander device (D-02).
- The Fermi-surface shift from the current is negligible as a rigid displacement (F-01, F-02).

Done well: several devices and both a- and c-axis currents; pulsed measurements that remove cumulative heating (C-02); a threshold criterion tested against an alternative; an explicit attempt to argue the thermal question from general principles (C-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A thermal origin is not excluded (C-01, C-04, C-06, C-07, E-05, E-06)

*Established from the paper.* The general argument (Supp. Sec. II) requires every heat leak to be a fixed function of local temperature and bath temperature (Eq. 4). Within that, a threshold defined by a resistivity level cannot rise with bath temperature, so simple self-heating with temperature-only cooling is excluded. Its Eq. 2 is not the switching current, but the conclusion can be recovered from the lowest steady-state temperature (C-05).

*What it leaves out.* The devices are immersed in liquid ³He (p. 3). The transition from nucleate to film boiling depends on the vapour density and so on bath conditions [C-013; hydrogen data, qualitative transfer only]. No ³He critical-flux data were opened.

*Derivation by this review.* S2 dissipates about 0.3–0.5 µW at threshold, about 1–1.5 W/cm² over its bar faces, and about 16 µW in the high state. A 1 ms pulse is far longer than the estimated sub-microsecond thermal time of the bar.

*Hypothesis of this review.* A boiling crisis in the bath, with a critical flux that rises on warming, would give a threshold that rises with bath temperature. It assumes a vapour film can heat the device by several kelvin. It would be falsified by an unchanged threshold in vacuum or at changed bath pressure and fixed temperature. It is not shown to be the cause.

The angle-sweep argument (C-01) does not discriminate, since a thermal instability is also abrupt at constant prior power. Without this exclusion, the "intrinsic" instability (C-07), the shared electronic character of FP and PM states (E-05) and switching between electronic states by current (E-06) are established only as a shared resistive switching.

*Would resolve it:* device thermometry; pulse widths down to below 1 µs; vacuum or pressurised bath at fixed temperature; two cross-sections on one substrate.

#### I-2: The SC2 critical current used for comparison (D-06)

The cited microstructure study keeps SC2 in the low-resistance state up to 0.44 kA/cm² for a-axis current [C-001], not ∼10⁻³ kA/cm². Bulk values of order 10⁻⁶ to 10⁻³ kA/cm² exist at lower fields [C-002]. For c-axis current, where SC3 also carries ≈10 kA/cm² (S5), the contrast can survive; for a-axis current the contrast that motivates "an additional pinning mechanism" is much smaller than stated or unknown.

#### I-3: Continuity with the high-temperature state is not shown (E-02)

No ρ(T) data at high current appear in the paper; Fig. 4b is a schematic. The symmetry argument built on it (E-03) is therefore unsupported.

## 4. Minor and cosmetic points

- 0.14 nΩ·cm is not an upper bound (D-01): it is the mean of noise with scatter ≈0.13 µΩ·cm, with a standard error of ≈9 nΩ·cm for about 200 points. The data support some tens of nΩ·cm, a drop of about 10⁴, not 10⁶, and the comparison with copper does not follow. The superconducting assignment stands.
- "Quantitatively reproduced" holds only qualitatively (B-10): at 31–32° the ρ = 150 µΩ·cm point is ≈21.5 kA/cm² in S2 and ≈11 in S4, and S4's transitions are broad. Supp. Sec. I itself reports the variation.
- The high state and the state above the end point have alike sizes, but their angle dependences part towards 54°: ≈378 against ≈70 µΩ·cm (B-18).
- Zero resistance is already absent at 13.4 kA/cm², not above 17 (B-04).
- Ref. 33 suggests possible magnetic sub-phases and does not support the paper's same-symmetry reading of its ripples (F-06, F-05).
- Ref. 10 shows a small drift of the wave vector between 1.5 and 3 K under pressure (F-07).
- The Kondo estimate is 20–90 times the measured threshold field; "one order" in current hides this (F-03).
- Bulk agreement is asserted without an overlay (A-06); the cuprate reference value was not checked (D-05).
- Unsupported asides: double step from contacts (B-17), thermal origin of the 31° slope (C-08), pinning mechanism (D-07), Γ(T) explanation (F-04), magnetization of the driven state (E-04), fluctuation coupling (F-09), generality for metals (F-10).
- Other narrowings: critical bistability (B-05), sharpness at all angles (B-08), isotropy of jc (D-08), first-order character (E-01), runaway derivation (C-05).
- Field sweeps are given as 0.35 K in the text and 0.3 K in the Fig. 1 caption; "universal voltage threshold" is a resistivity threshold in the supplement. No data-availability statement.

## 6. References

Refs. 4, 11, 12, 13, 35 support their use. Refs. 10, 16, 21, 23, 25 support in part. Ref. 15 supports the device statements but contradicts the SC2 a-axis value. Ref. 33 does not support the inference drawn from it. Refs. 19 and 24 could not be read; refs. 17, 18, 20, 22, 26, 27 were not opened. All sources read were preprint versions. All 41 reference-list records looked up match.

## 7. Methods

Sound: device design for high current density, multiple devices and current directions, threshold robustness, meander geometry for sensitivity. Gaps: no device thermometry, pulse-width or cooling variation; no uncertainties; a noise average treated as a bound; no device overlay; no data statement.

## 8. What would settle the open questions

1. Threshold at fixed temperature in vacuum, gas or pressurised bath (smallest set for I-1, with 2).
2. Pulse width from below 1 µs to 1 ms, and on-chip thermometry.
3. ρ(T) at fixed high current up to about 20 K (I-3).
4. Jc(T) for S2–S5 on one plot with dimension uncertainties (C-03, B-10).
5. Standard error and point count of the SC3 average (D-01).
6. a-axis jc in SC2 and SC3 on one device (I-2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Current-induced high-resistivity state | established |
| B-02: Sharp rise above about 10 kA/cm² | established |
| B-03: High state compared with the critical-end-point resistivity | established |
| C-03: Jc increases with temperature | established (up to about 1.6 K, as the body states) |
| C-04: Thermal origin ruled out | established in part |
| C-07: Intrinsic current-driven instability | established in part |
| E-05: Commonality of FP and PM | established in part |
| E-06: Current switches electronic states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Upper critical fields near 70 T | 1 | Supported | — | High |
| A-02 | Magnetization jump at the metamagnetic transition | 1 | Supported | — | High |
| A-03 | SC3 survives disorder that removes other phases | 1 | Supported | — | High |
| A-04 | SC2 and SC3 nearly meet | 1 | Supported | — | High |
| A-05 | Microstructures reproduce the phase diagram | 1 | Supported | — | High |
| A-06 | Quantitative agreement with bulk crystals | 2 | Partially Supported | Minor | Medium |
| A-07 | Device quality | 2 | Supported | — | Medium |
| A-08 | Metamagnetic step and end point | 1 | Supported | — | Medium |
| A-09 | Current density reachable | 1 | Supported | — | High |
| B-01 | Current-induced high-resistivity state | 2 | Supported | — | High |
| B-02 | Sharp rise above about 10 kA/cm² | 2 | Supported | — | High |
| B-03 | High state compared with the critical-end-point resistivity | 2 | Supported | — | High |
| B-04 | Where zero resistance disappears | 1 | Contradicted | Minor | High |
| B-05 | Telegraph noise as critical bistability | 2 | Partially Supported | Minor | Medium |
| B-06 | High state extends past the critical angle | 2 | Supported | — | High |
| B-07 | Threshold in the PM E–J curve | 2 | Supported | — | High |
| B-08 | Equally sharp transitions from flat backgrounds | 2 | Partially Supported | Minor | High |
| B-09 | High state more resistive at base temperature | 1 | Supported | — | High |
| B-10 | Quantitative reproduction in other samples | 2 | Contradicted | Minor | High |
| B-11 | Sample-to-sample spread of Jc* | 1 | Supported | — | Medium |
| B-12 | Temperature trend in S4 and S5 | 2 | Supported | — | Medium |
| B-13 | Above 1.75 K | 2 | Supported | — | High |
| B-14 | Dip of Jc* near the metamagnetic angle | 2 | Supported | — | High |
| B-15 | Threshold choice | 1 | Supported | — | High |
| B-16 | Asymmetry of Jc*(θ) | 2 | Supported | — | High |
| B-17 | Double step from contacts | 2 | Unsupported | Minor | Medium |
| B-18 | High state resembles the state above the end point | 2 | Partially Supported | Minor | High |
| C-01 | Angle sweep and heating | 3 | Partially Supported | Major | High |
| C-02 | Pulsed E–J | 1 | Supported | — | Medium |
| C-03 | Jc increases with temperature | 2 | Supported | — | High |
| C-04 | Thermal origin ruled out | 3 | Partially Supported | Major | Medium |
| C-05 | Thermal-runaway model | 2 | Partially Supported | Minor | High |
| C-06 | No thermal-runaway scenario | 3 | Partially Supported | Major | Medium |
| C-07 | Intrinsic current-driven instability | 3 | Partially Supported | Major | Medium |
| C-08 | Slope at 31° not thermal | 2 | Unsupported | Minor | Medium |
| D-01 | Upper bound of 0.14 nΩ·cm | 2 | Unsupported | Minor | High |
| D-02 | SC3 is a superconductor | 1 | Supported | — | Medium |
| D-03 | SC3 critical current | 2 | Supported | — | High |
| D-04 | Typical for heavy fermions | 1 | Supported | — | Medium |
| D-05 | Two percent of a cuprate conductor | 1 | Cannot Evaluate | Minor | Low |
| D-06 | SC2 critical current of 1 A/cm² | 2 | Contradicted | Major | High |
| D-07 | Additional pinning mechanism | 2 | Unsupported | Minor | Medium |
| D-08 | jc isotropic in SC3 | 2 | Partially Supported | Minor | Medium |
| E-01 | First-order-like transition | 2 | Partially Supported | Minor | Medium |
| E-02 | No transition on heating from the high-current state | 3 | Unsupported | Major | High |
| E-03 | Common symmetry and critical line | 3 | Unsupported | Minor | Medium |
| E-04 | Magnetization of the current state | 3 | Unsupported | Minor | Medium |
| E-05 | Commonality of FP and PM | 3 | Partially Supported | Major | Medium |
| E-06 | Current switches electronic states | 3 | Partially Supported | Major | Medium |
| F-01 | Fermi-surface shift estimate | 1 | Supported | — | High |
| F-02 | Rigid shift is too small | 1 | Supported | — | Medium |
| F-03 | Kondo-coherence field estimate | 2 | Partially Supported | Minor | High |
| F-04 | Scattering explains Jc(T) | 3 | Unsupported | Minor | Medium |
| F-05 | No known field-induced order | 2 | Partially Supported | Minor | Medium |
| F-06 | What the ripple study concluded | 2 | Unsupported | Minor | High |
| F-07 | Wave-vector change under pressure | 1 | Partially Supported | Minor | High |
| F-08 | Fermi-surface reconstruction | 1 | Supported | — | High |
| F-09 | Coupling of fluctuations to carriers | 2 | Unsupported | Minor | Medium |
| F-10 | Metals generically | 2 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Nature Communications 16, 10308 (2025) | full_text | confirmed |
| C-002 | Wu et al., Nature 657, 632 (2026) | full_text | confirmed |
| C-003 | Wu et al., Metamagnetic ripples in the UTe2 high magnetic field phase diagram, arXiv:2503.11362 | full_text | confirmed |
| C-004 | Knafo et al., Communications Physics 4, 40 (2021) | full_text | confirmed |
| C-005 | Miyake et al., J. Phys. Soc. Jpn. 88, 063706 (2019) | full_text | confirmed |
| C-006 | Niu et al., Physical Review Research 2, 033179 (2020) | full_text | confirmed |
| C-007 | Knafo et al., Physical Review X 15, 021075 (2025) | full_text | confirmed |
| C-008 | Majumdar et al., Physical Review B 68, 012504 (2003) | full_text | confirmed |
| C-009 | Wulferding et al., Applied Physics Letters 117, 252601 (2020) | full_text | confirmed |
| C-010 | Lewin et al., Science 389, 512 (2025) | full_text | confirmed |
| C-011 | Frank et al., Nature Communications 15, 3378 (2024) | full_text | confirmed |
| C-012 | Aoki et al., J. Phys. Soc. Jpn. 93, 123702 (2024) | full_text | confirmed |
| C-013 | Nikolayev et al., Experimental evidence of the vapor recoil mechanism in the boiling crisis, arXiv:1601.06934 | full_text | confirmed |
| C-014 | Gurevich and Mints, Reviews of Modern Physics 59, 941 (1987) | metadata | unverified |
| C-015 | Jiang et al., IEEE Trans. Appl. Supercond. 29, 1 (2019) | metadata | unverified |
| C-016 | Helm et al., Nature Communications 15, 37 (2024) | metadata | unverified |
| C-017 | Wu et al., PNAS 122, e2422156122 (2025) | metadata | unverified |
| C-018 | Wüchner et al., Solid State Communications 85, 355 (1993) | metadata | unverified |
| C-019 | Pollini et al., J. Low Temp. Phys. 90, 15 (1993) | metadata | unverified |
| C-020 | Moll et al., Nature Communications 6, 6663 (2015) | metadata | unverified |
| C-021 | Ronning et al., Nature 548, 313 (2017) | metadata | unverified |
| C-022 | JCGM 100:2008, Guide to the expression of uncertainty in measurement | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; values were read from plots (typically ±5%, larger for the noise scatter, ±30%).
- References were read as arXiv versions; a statement changed before publication would not be seen.
- Several publisher, repository and university hosts were not reachable from this session. No ³He boiling or vapour-pressure source was opened; numbers marked as recalled are unverified.
- The device heat-flux and thermal-time figures are order-of-magnitude estimates.
