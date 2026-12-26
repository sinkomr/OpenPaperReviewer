# Review of "Signature of charge-3e tunneling in twisted cuprate Josephson junctions"

| | |
|---|---|
| Paper | arXiv:2611.07708v1 |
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

The paper reports Shapiro steps at multiples of hf/3e, rather than hf/2e, in two 45°-twisted Bi-2212 junctions, and reads this as Josephson tunneling of three electrons. The observation is well supported: it holds over several frequencies, powers, temperatures and cool-downs, and in a second device. The three-electron interpretation is not established. The only evidence for it is the step spacing, and ordinary routes to fractional steps are not tested; the authors' own earlier paper reports current-induced steps at ±1/3 and ±2/3 of hf/2e in the same kind of junction (the latter is hf/3e) and suggests trapped vortices and parallel paths as the cause. The half steps added by annealing do not help decide, and the link to doping and charge order is confounded by a 35-40-fold difference in critical current density.

**In plain language.** A junction between two superconductors, lit with microwaves, shows voltage steps whose height normally reveals that electrons cross in pairs. Here the steps are two thirds of the usual height, which the authors read as electrons crossing three at a time. The steps look real, but other causes of odd step heights have not been ruled out.

## 2. What the paper establishes

- A ladder of steps at nhf/3e, with no hf/2e step before annealing, in device A1 (B-01, B-03, B-04), and for |n| ≤ 2 in device A2 (B-05).
- Step widths that oscillate with power and fall with n (B-06); the ladder persists to 50 K and more weakly to 70 K (C-01).
- A current-annealing-induced diode effect with quantized output (D-01, D-02), and new features midway between rungs (D-04).
- Methods done well: several frequencies, full power maps, three cool-downs and an ordinary-behaviour control device (B).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Three-electron tunneling is not established against ordinary fractions (F-01, F-02)

A step spacing of hf/3e is what a dominant effective 3e response would give, but it does not by itself count the tunneling charge. The network argument (p. 13) that no total step can lie below hf/2e holds for series chains of integer-step junctions only; parallel paths with trapped flux, or higher harmonics, give fractions. Ref. [25] (read as arXiv:2512.01586v1; C-001) reports ±1/3 and ±2/3 of hf/2e after current annealing in 45° junctions. In favour of the paper: the missing hf/2e rung and the stability over cool-downs are hard to get from the simplest fraction scenarios. What is missing is a test: field dependence, a parallel-path or RCSJ simulation with measured parameters, or an independent probe of charge such as flux periodicity. Theoretical note (argument, not a finding of error): sin(3φ/2) is not 2π-periodic and moving three electrons changes each side's parity; the paper raises the first point and offers only a speculative mechanism.

#### I-2: The annealing data do not discriminate (D-05, D-06)

The features that appear after annealing, at 1/2, 3/2 and 5/2 of hf/3e, are exactly 1/3, 1 and 5/3 of hf/2e. So the set 1/2, 1, 3/2, 2, 5/2 (hf/3e) equals the thirds ladder 1/3, 2/3, 1, 4/3, 5/3 (hf/2e). The conclusion that the earlier steps are "integral" does not follow from these features (D-05). After −1 mA annealing the asymmetric steps stay on the hf/3e grid (Fig. 4b, c), so the spacing survives; the rungs added at 1.5 mA do not decide the unit, and the abstract's appeal to annealing needs that limit (D-06). Points for the authors: the 3/2 feature (the ordinary hf/2e step) is faint, and a thirds reading must explain why 1/3, 1 and 5/3 of hf/2e are absent before annealing. A model of rung widths could turn this into evidence.

#### I-3: The doping and charge-order link is confounded (F-06, F-07)

ED Table 1 gives Jc ≈ 5.5 (A1), 6.3 (A2) and 218 A/cm² (B). Devices with Tc = 80-82 K show ordinary steps (ED Table 2), close to the 77-78 K of A1 and A2. Two devices cannot separate doping from a weak or non-uniform interface, and no charge order is measured. Listing Jc for all devices and adding low-Tc devices with matched Jc would settle it.

## 4. Minor and cosmetic points

- A-03: device B is 85 K (Fig. 1e, tables), not "88 K"; there is no inset.
- B-02: "never been observed" holds for a ladder with no hf/2e step (none found in one web search), but [25] already shows steps at hf/3e voltages, as thirds beside hf/2e steps; the text should say so.
- A-04: oxygen out-diffusion is not tested.
- A-05: the dc voltage chain is not described; histograms read 1.02 hf/3e (2% high).
- B-07: the width argument addresses one weak alternative.
- C-02: 70 K is 91% of 77 K, not 93%.
- C-03: Ic is finite at 80 K, above the stated Tc; the "standard" curve is unnamed.
- C-04, C-05: temperature and cycling exclude some fraction scenarios, not all.
- D-03: ED Fig. 4d,e show an input of about ±150 µA ("mA" axis), against Ic ≈ 60 µA and about ±15 µA in Fig. 4c.

![Input, output and histograms of the rectification test](figures/ed_fig4de.png)

*What to look at: the input axis in mA and the 1.02 labels. From Extended Data Fig. 4d,e of Zhu et al., arXiv:2611.07708v1; cropped.*

- D-07, D-08: simulations lack parameters; ED Fig. 6 contains no sin φ term.
- E-01: the transparent-junction relation is I ∝ sin(φ/2) sgn(cos(φ/2)), 2π-periodic, so odd steps do not vanish without a parity-conserving condition (C-002).
- E-04: ref. 26 is not the authors' fabrication work.
- E-05: data DOI is a placeholder.
- F-04: the charge-6e temperature behaviour is from one kagome system.
- F-05: the excitonic mechanism is speculation without calculation.
- Figure labels: Fig. 3e axis "Ic" should be I; Fig. 4e,f colour-bar units are swapped. Ref. 15 duplicates ref. 8.

## 6. References

[17], [22] and [27] support their use (read as preprints). [25] supports the metastability comparison, qualifies the novelty wording and bears on the exclusion arguments. [28] supports the 6e statement only for its own system. [26] is not the fabrication reference it is cited as. [9] and the text of [26] could not be read.

## 7. Methods

Spectroscopy across frequency, power, temperature and cool-downs is sound. Gaps: voltage-chain description and calibration; a control matched in temperature, power and Jc; tests of ordinary fraction mechanisms; junction parameters; simulation parameters; exclusion criterion for jumps; data deposit.

## 8. What would settle the open questions

1. Smallest set for I-1: the Ic(B) pattern of A1 and the ladder against a small perpendicular field, plus RCSJ/parallel-path simulations with measured R, C and Ic.
2. An independent charge probe: h/3e flux periodicity in a loop containing such a junction, or noise.
3. Jc for all devices; more low-doping devices with matched Jc.
4. A same-session 2e reference junction on the A1 voltage chain; explain the 1.02.
5. A quantitative model of rung widths before and after annealing.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: steps at nhf/3e observed | established |
| D-06: all dependences point to hf/3e as unit | established in part |
| F-01: tunneling of a trio of electrons | established in part |

For F-01 the established part is only that the steps behave as an effective 3e response would; three-electron tunneling itself is not shown.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tunneling measured at the twisted interface only | 1 | Supported |  | Medium |
| A-02 | 45° twist confirmed by TEM | 1 | Supported |  | Medium |
| A-03 | Tc about 10 K below "optimal Tc of 88 K in device B" | 1 | Contradicted | Minor | High |
| A-04 | Oxygen out-diffusion forms these junctions | 2 | Unsupported | Minor | Medium |
| A-05 | Instrumental origin ruled out | 2 | Partially Supported | Minor | Medium |
| B-01 | Steps at nhf/3e are observed | 3 | Supported |  | High |
| B-02 | The hf/3e unit has never been observed before | 2 | Partially Supported | Minor | Medium |
| B-03 | Missing standard sequence is not a resolution limit | 2 | Supported |  | High |
| B-04 | Step voltages are linear in frequency with slope nh/3e | 2 | Supported |  | High |
| B-05 | Reproduced in device A2 | 3 | Supported |  | Medium |
| B-06 | Step widths oscillate with power and fall with n | 1 | Supported |  | High |
| B-07 | Monotonic widths argue against the competing scenario | 2 | Partially Supported | Minor | Medium |
| C-01 | Sequence robust over a wide temperature range | 2 | Supported |  | High |
| C-02 | Range quoted as 2% to 93% of Tc | 1 | Contradicted | Cosmetic | High |
| C-03 | Critical current follows the standard temperature dependence | 1 | Partially Supported | Minor | Medium |
| C-04 | Persistence excludes an integer-plus-fraction mixture | 3 | Partially Supported | Minor | Medium |
| C-05 | Thermal-cycle reproducibility distinguishes from trapped flux | 2 | Partially Supported | Minor | Medium |
| D-01 | Diode effect after annealing | 1 | Supported |  | High |
| D-02 | Quantized half-wave output | 2 | Supported |  | Medium |
| D-03 | Input waveform of the rectification test | 1 | Contradicted | Minor | High |
| D-04 | Half-integer features after annealing | 2 | Supported |  | Medium |
| D-05 | Half-integers show the earlier steps were integer | 3 | Unsupported | Major | Medium |
| D-06 | All dependences point to hf/3e as the unit | 3 | Partially Supported | Major | Medium |
| D-07 | Simulation captures diode effect with half steps | 2 | Partially Supported | Minor | Medium |
| D-08 | ED Fig. 6 reaffirms absence of the sin(2eVt/ħ) term | 2 | Unsupported | Minor | High |
| E-01 | Highly transparent junctions give only even steps | 1 | Contradicted | Minor | High |
| E-02 | Harmonic m gives steps at nhf/2me | 1 | Supported |  | High |
| E-03 | Topological scenario has 4e as lowest order | 1 | Supported |  | High |
| E-04 | Fabrication follows "our previous works" [26] | 1 | Contradicted | Cosmetic | High |
| E-05 | Source data deposited | 1 | Cannot Evaluate | Minor | High |
| F-01 | Josephson tunneling of a trio of electrons | 3 | Partially Supported | Major | Medium |
| F-02 | A network of standard junctions cannot go below hf/2e | 3 | Partially Supported | Major | High |
| F-03 | Two identical 6e junctions in series are implausible | 2 | Supported |  | Medium |
| F-04 | Charge-6e occurs in a narrow temperature window | 2 | Partially Supported | Minor | Medium |
| F-05 | Excitonic order could give sin(3φ/2) | 3 | Unsupported | Minor | Medium |
| F-06 | Effect occurs only in the underdoped regime, implicating competing order | 3 | Unsupported | Major | High |
| F-07 | Highlights interplay of competing charge orders | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. [25], Zhu et al., NSR 13, nwaf569 | full_text | confirmed |
| C-002 | Agraït, Yeyati, van Ruitenbeek, Phys. Rep. 377, 81 | full_text | confirmed |
| C-003 | Ref. [17], Can et al. | full_text | confirmed |
| C-004 | Ref. [28], Ge et al. | full_text | confirmed |
| C-005 | Ref. [22], Zhu et al. | full_text | confirmed |
| C-006 | Ref. [27], Wang et al. | full_text | confirmed |
| C-007 | Ref. [26], Early et al. | metadata | unverified |
| C-008 | Ref. [9], Golubov et al. | metadata | unverified |
| C-009 | Publisher correction to ref. [8] | metadata | unverified |

## Appendix C: Limits of this review

- Preprint versions of [17], [22], [25], [27], [28] were read; published versions were not opened. The I-1 finding rests on the preprint of [25].
- [9] and [26] were not read. The publisher correction to ref. 8 was confirmed as a record only.
- Source data are not available; values were read from figures.
- The novelty search was one web search and is not exhaustive.
- Arguments about parity, periodicity and junction networks are the reviewer's reasoning and should be checked by a specialist.
