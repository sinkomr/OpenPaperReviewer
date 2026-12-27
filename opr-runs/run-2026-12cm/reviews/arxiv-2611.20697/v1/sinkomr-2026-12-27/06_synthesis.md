# Review of "Unconventional Magneto-Optical Kerr Effect beyond Magnetization Scaling Driven by Pulse-Field-Induced Metamagnetism in Fe2Mo3O8"

| | |
|---|---|
| Paper | arXiv:2611.20697v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports polar Kerr measurements at 1550 nm on one Fe2Mo3O8 crystal in pulsed fields to 60 T, and a large, structured transient at the field-induced antiferromagnetic to ferrimagnetic transition. The observation holds: it is visible before background subtraction, repeats at about 4 K, reverses with field polarity and is absent in a pulse that stays below the transition. It is far larger than any mix of the two bulk-phase values and does not track the bulk magnetization. What does not hold is the explanation and the classification. No measurement isolates a phase interface, a single narrow wall in a 6 µm spot would need an implausibly large Kerr angle, and of "a new class of response emerging exclusively at the boundary" only the narrower statement, a large transient at the transition that does not scale with magnetization, is established.

**In plain language.** The experiment shines light on a small spot of a crystal while a very strong magnet pulse flips its magnetic state, and records how the light's polarization turns. It sees sharp, repeatable wiggles during the flip. Those wiggles appear to be real, but the paper has not shown what causes them.

## 2. What the paper establishes

- Kerr data to 60 T and at 1.4 K (A-01), with a linear background removal that is shown against raw data (A-03).
- A large nonmonotonic signal at the transition (B-01, B-02, B-04), absent without the transition (B-05) and repeatable at about 4 K (B-06).
- It is not proportional to the bulk magnetization (C-01, C-02) and the spikes exceed any weighted average of the bulk-phase values (C-06).
- At 35 K the structure depends on the pulse used (D-01, D-02); at 1.4 K the return spikes are absent and a remanent signal stays (D-07).
- Pulsed-field Kerr rotation reveals structure that bulk magnetization does not (F-02).

Done well: a nonreciprocity-selective interferometer (A-02), both field polarities, two optical powers, and a below-transition control pulse.

## 3. Main problems

### 3.1 Critical

#### I-1: The interface origin is not shown (E-01, E-02)

The abstract infers that the excess anomaly comes from AFM-FRM interfaces. The support is that bulk phases cannot give it, a schematic (Fig. 5) and imaging from Ref. [25]. As an estimate made in this review, one wall of width w across a 6 µm spot fills about 4w/(πD) of it, so 17 mrad needs a local Kerr angle of about 8 rad for w = 10 nm and 0.8 rad for 100 nm (uniform spot, linear mixing, one wall). Neither is plausible. A micrometre-wide region (about 80 mrad at 1 µm) or many walls would be needed, and neither is shown. A single passing wall would also give one lobe, not several sign changes. The preprint of Ref. [25] [C-006] shows dark rims in intensity images of a Zn-doped crystal at 625 nm; it states no interface Kerr angle and draws no conclusion about interface magnetization. Its rims are micrometres wide, which leaves room for a broad boundary region, but they are not a measured nonreciprocal rotation. Published version of Ref. [25] not opened.

What would resolve it: two spots, or two spot sizes, recorded in one pulse, or time-resolved imaging.

### 3.2 Major

#### I-2: A new class of response confined to the phase boundary is not established (F-01)

What stands is narrower: a large transient Kerr signal that does not scale with bulk magnetization accompanies the transition (Fig. 2c,d; Fig. S5). "New class" needs a mechanism, which is open by the paper's own account (p. 4), and the paper places the low-temperature hump inside the AFM phase (p. 5), which conflicts with "exclusively at the boundary" unless only the spikes are meant. One crystal and one spot were measured.

What would resolve it: an identified mechanism with a prediction, tested on a second specimen or material.

#### I-3: Unconventional-AHE analogy and excess-MOKE structures go further than the data (C-03, C-07)

Departure from magnetization scaling is shown; an off-diagonal conductivity of new origin is not separated from unequal response of the two Fe sites [C-004] or local behaviour differing from bulk. Something beyond the two bulk responses acts at the transition; that it is a magnetic structure is not shown. Spectral Kerr rotation and ellipticity, and a reference sample in the same fixture, would address both.

#### I-4: A change of driving mechanism does not follow from the change in reproducibility (D-03)

A thermally activated creep law, fitted to domain growth in the doped compound and extrapolated, reproduces its hysteresis broadening [C-006], so a different shot-to-shot scatter at 35 K need not mean a different mechanism. Only two to three shots per condition are compared. A shot series at several temperatures and sweep rates is needed.

## 4. Minor and cosmetic points

- C-05: the up-sweep MOKE anomaly fields lie above the bulk transition fields at 25-55 K (read from Figs. 1d and 4, ±1 T; about 10 against 4.5 T at 55 K), while the down-sweep fields agree within about 1 T at 25-35 K. The paper states that the two do not coincide and offers untested reasons (p. 4). A 15-T pulse at 53-55 K gives anomalies at 3-4 T (Fig. S7), unlike the 60-T pulse; matched pulse shapes would settle it.
- D-08 (Unsupported): in Fig. S6 the second 1.4-K shot starts near +1 mrad in -∆θK, while the FRM level and the first shot's end are near -1 mrad. A linear mix of AFM and that FRM state cannot give +1. An opposite domain, a shifted zero or a non-additive boundary contribution is involved, so the value is not evidence for the stated coexistence.

![Fig. S6 of the paper, cropped](figures/figS6_zero_levels.png)

*Compare the start of the second shot (offset 10 mrad) with the end of the first shot (offset 0). From Fig. S6 of Yamane et al., arXiv:2611.20697v1; cropped.*

- A-05: small reflectivity change does not exclude spectral changes of σxy.
- B-03: the FRM-state level stays near -1 mrad while M grows about fourfold, so it should not be tied to the size of the net moment.
- B-07: the power comparison bounds optical heating only.
- D-04: thermal-fluctuation reading needs shot temperatures and history.
- E-03, E-04, E-05, E-06: the phase at the spot under the hump is not measured; precursor, homogeneity and quantum-fluctuation readings are proposals.
- The paper does not discuss the faint 75-K step above TN (D-06), nor the non-monotonic dependence of up-sweep fields on pulse height (D-01).

## 6. References

Refs. [14], [27], [38], [47] and [9] support their use (all read as preprints or arXiv versions). Ref. [25] supports its use only in part. The sublattice dependence of Kerr response in ferrimagnets [C-004] is relevant and not cited.

## 7. Methods

The instrument design, raw-signal display, polarity reversal and below-transition control are sound. Missing: time resolution and noise floor, a blank or reference run, a statement of how zero is set per shot, matched comparison with magnetization, a second spot or crystal, more than one wavelength, and a data deposit.

## 8. What would settle the open questions

1. Two spots or two spot sizes in the same pulse, or time-resolved imaging (with item 2, the smallest set for I-1).
2. A reference sample beside the crystal in the fixture, and Kerr spectra or a second wavelength.
3. A second crystal.
4. Magnetization and Kerr data with identical pulse shapes and sample temperature recorded.
5. Shot series with a logged history at several temperatures and sweep rates.
6. Raw pre-pulse readings and data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: first pulsed MOKE to 60 T and 1.4 K | established |
| B-01: huge nonmonotonic transient at the transition | established |
| B-06: highly reproducible at low temperature | established |
| C-02: no scaling with bulk magnetization | established |
| C-03: analogue of unconventional AHE | established in part |
| D-02: history and protocol dependence at elevated temperature | established |
| D-03: change of driving mechanism | established in part |
| E-01: excess anomaly from phase interfaces | not established |
| F-01: new class of response exclusive to the boundary | established in part |
| F-02: pulsed magneto-optics as a probe of hidden phenomena | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Field and temperature range | 2 | Supported | none | Medium |
| A-02 | Sagnac rejects reciprocal birefringence | 1 | Supported | none | High |
| A-03 | Field-linear background | 1 | Supported | none | Medium |
| A-04 | Reflectivity nearly constant | 1 | Supported | none | Medium |
| A-05 | Spectral change excluded | 2 | Unsupported | Minor | High |
| B-01 | Huge nonmonotonic transient | 2 | Supported | none | High |
| B-02 | Up-sweep hump | 1 | Supported | none | High |
| B-03 | FRM-state Kerr angle from net moment | 2 | Partially Supported | Minor | Medium |
| B-04 | Down-sweep spikes | 1 | Supported | none | High |
| B-05 | Absent without reaching FRM | 2 | Supported | none | High |
| B-06 | Low-temperature reproducibility | 2 | Supported | none | High |
| B-07 | Data reflect intrinsic properties | 2 | Partially Supported | Minor | High |
| C-01 | Different lineshapes | 1 | Supported | none | High |
| C-02 | No scaling with bulk magnetization | 2 | Supported | none | Medium |
| C-03 | Analogue of unconventional AHE | 3 | Partially Supported | Major | Medium |
| C-04 | Anomalies within transition field range | 1 | Supported | none | High |
| C-05 | Anomaly fields follow bulk transition | 2 | Partially Supported | Minor | Medium |
| C-06 | Not a mix of bulk responses | 2 | Supported | none | Medium |
| C-07 | Excess-MOKE metastable structures | 3 | Partially Supported | Major | Medium |
| D-01 | Position and lineshape vary between pulses | 2 | Supported | none | High |
| D-02 | History and protocol dependence at elevated T | 2 | Supported | none | Medium |
| D-03 | Change of driving mechanism | 2 | Partially Supported | Major | Medium |
| D-04 | Thermal fluctuations | 2 | Partially Supported | Minor | Medium |
| D-05 | Temperature evolution | 1 | Supported | none | High |
| D-06 | Anomalies gone at 75 K | 1 | Supported | none | Medium |
| D-07 | 1.4 K behaviour | 2 | Supported | none | High |
| D-08 | Coexistence before second 1.4-K pulse | 2 | Unsupported | Minor | Medium |
| E-01 | Interfaces cause the excess anomaly | 3 | Unsupported | Critical | Medium |
| E-02 | Prior imaging of interface Kerr response | 2 | Partially Supported | Major | Medium |
| E-03 | Hump lies in the AFM phase | 2 | Partially Supported | Minor | Medium |
| E-04 | Hump as precursor fluctuations | 2 | Unsupported | Minor | Medium |
| E-05 | Homogeneous transition | 2 | Partially Supported | Minor | Medium |
| E-06 | Quantum-fluctuation driven | 3 | Unsupported | Minor | High |
| F-01 | New class of response | 3 | Partially Supported | Major | Medium |
| F-02 | Pulsed magneto-optics as probe | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ikeda et al., pulsed-field MOKE (Ref. [27]) | full_text | confirmed |
| C-002 | Xia et al., Sagnac interferometer (Ref. [38]) | full_text | confirmed |
| C-003 | Reschke et al., Fe2Mo3O8 optical spectroscopy, arXiv:2004.14038 | full_text | corrected |
| C-004 | Fleischer et al., Kerr effect in a compensated ferrimagnet, arXiv:1806.07719 | full_text | confirmed |
| C-005 | Chen et al. (Ref. [14]) | full_text | confirmed |
| C-006 | Matsuura et al. (Ref. [25]) | full_text | confirmed |
| C-007 | Ghara et al. (Ref. [47]) | full_text | confirmed |
| C-008 | Watanabe et al. (Ref. [9]) | full_text | confirmed |

## Appendix C: Limits of this review

Cited works were read as arXiv versions, not published versions, and mostly in the passages relevant to the point; published records were confirmed by identifier or index lookup where one exists. The nature.com page of Ref. [25] returned HTTP 503. No raw data were available. Values read from plots carry about ±1 T and ±0.3 mrad. The priority statement A-01 rests on two web searches. References of low priority were checked by record only or not at all. The interface estimate is this review's own and assumes uniform illumination and linear mixing.
