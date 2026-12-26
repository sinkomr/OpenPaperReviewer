# Review of "Radiation Response of NbN Superconducting Nanowire Single-Photon Detectors Under 210Po Alpha-Particle Irradiation"

| | |
|---|---|
| Paper | arXiv:2611.21762, v1 |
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

The paper exposes two 5 nm NbN nanowire single-photon detectors to a 210Po alpha source for 200 h, keeps two as controls, and reports no systematic change, with a simulated dose of 8.49 Mrad and 5.67e-7 dpa in the film. The measurements show no large degradation: currents did not fall, the shape of the normalized photon response held, and dark-count shifts matched the controls. Three things limit the conclusions. The fluence, and so the dose and dpa, rests on a geometric factor that sends the whole source activity into the forward half-space and is probably high by at least a factor of two. Only normalized photon counts are shown, so a loss of detection efficiency would not be visible. And with two devices per group the small Tc drop seen only in the irradiated pair is not resolved. Separately, the bias-shift bar chart (Fig. 5d) does not follow from the curves it is meant to summarize.

**In plain language.** Two tiny light sensors were left next to a radioactive source for about eight days and still worked about as before. How much radiation they actually received was calculated, not measured, and the calculation probably overstates it. The test did not show whether they still catch the same fraction of light. It is a promising first test, not yet proof that they are safe for space.

## 2. What the paper establishes

- Two unirradiated devices were measured alongside (A-01); this control design is what shows that the dark-count shifts are not specific to irradiation (D-06).
- The simulations give a sound depth picture: the surface film sits far from the damage peak near 11.5 µm (B-05), and replacing the air gap by a mean energy is reasonable (A-03). The dose per incident alpha passes an independent stopping-power check (B-01). The split of that energy between the primary and secondary electrons is plausible (B-03).
- Current-voltage and R-T curves of an irradiated device are essentially unchanged (C-04); the normalized photon response keeps its shape (D-01); dark-count slopes did not increase (D-03); dark-count shifts match the controls (D-06).
- Literature statements on semiconductor detectors, particle detection by nanowires, and He-ion effects hold at the access reached (E-05, E-08, E-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The fluence, and everything scaled from it, is not established (A-02, B-01, B-02)

Eq. (1) divides the solid angle by 2π ("Assuming emission into the forward hemisphere") and multiplies by the full 500 µCi. A source emits into 4π, so unless the rating is a forward surface emission rate, which the paper does not say, the factor should be solid angle/4π and the fluence halves. With a 1 cm x 2 cm window at 0.85 cm the paper's factor is 0.2525 and its inputs give 1.65e12 cm^-2 before decay, so 1.27e12 also implies an unstated 52 d since calibration. The window size is a visual estimate, and foil and self-absorption losses, which would lower the fluence further, are not modelled. The per-alpha dose checks out (8.49 Mrad per 1.27e12 cm^-2); the accumulated dose is then about 4 Mrad or less, and the dpa about 3e-7 or less. The source page could not be opened, so confidence is Medium. A measured flux at the sample position would settle it.

#### I-2: A null on two devices per group is stated more firmly than the data allow (C-01, C-02)

Read from Fig. 4c, Tc fell in both irradiated devices (-0.033 and -0.11 K) and rose in both controls (+0.013 and +0.033 K). The paper reports the decrease and calls it comparable to the variability between devices and between repeated measurements, but no repeated Tc measurement is shown. The effect is at most about 1 % of Tc and may well be measurement scatter; the paper does not show which. Isw and Ir did not decrease, so the conclusion survives in that narrower form; how much weight a 1 % change deserves is a judgement (confidence Medium). Repeated cooldowns and more devices would resolve it.

#### I-3: Detection efficiency is not tested (D-07)

Fig. 5a shows LCR-DCR divided by its own maximum against current divided by a per-sweep value. A uniform loss of efficiency leaves these curves unchanged. Count rate at a fixed, monitored optical power before and after would settle it.

#### I-4: Resilience and fitness for radiation environments go beyond the test (E-01, E-02)

What is shown: two devices survived a warm exposure to one alpha source with no large change. The dose is uncertain (I-1), efficiency and transient response were not measured (I-3), bias state and delay before remeasurement are not stated, and no other particle or energy was tried (the paper lists these as future work).

### Data-analysis errors that change numbers but not conclusions (D-08, C-03, E-07 are Minor)

![Fig. 5a photon-count curves above Fig. 5d bias-shift bars](figures/fig5a_vs_5d.png)

*What to look at. In the third panel of the top row (Irradiated 1) the "after" curve lies to the left of "before", a negative shift; the bars below show Irradiated 1 positive at 20 % and 70 %. From Fig. 5 of Incalza et al., arXiv:2611.21762v1; cropped and rearranged.*

Recomputed from the plotted points, the 20/50/70 % shifts are C1 +0.015/+0.007/+0.015, C2 -0.007/-0.024/-0.024, I1 -0.027/-0.023/-0.016, I2 -0.004/+0.001/+0.015. The shifts remain small, so the conclusion survives, so they are small (D-04), but Fig. 5d and the quoted range (-0.055 to 0.025) need correction (D-08).

## 4. Minor and cosmetic points

- A-01: irradiated and control devices appear to come from different halves of the chip (Sec. II-B implies it).
- B-04: the Ed = 20-35 eV sensitivity is announced and never reported.
- B-06: low dpa is consistent with stability, not shown to cause it.
- C-03: irradiated Isw values are not "within the range defined by the control devices"; they are lower both before and after. No current decreased.
- D-02: DCR at fixed current rose about 2.6 to 4.4 times in all four devices; the increase is shared with controls. In the third panel of Fig. 5b the bottom label "10^0" should read 10^1.
- D-03: the Control 1 "before" slope (1.17) does not follow from the plotted points under the stated window (0.75 with the isolated high-current point, 1.57 without).
- D-06: Irradiated 1 shows counts at low bias after exposure (mostly 10-60 Hz, up to about 600 Hz near 7-8 µA) that the paper does not mention; its earlier sweep hardly covers that range.
- D-08: the Fig. 5d label "-0.04" sits where the scale reads -0.02.
- D-05: one recomputed irradiated shift is marginally outside the control range.
- E-03: the silicon-equivalent dose at the quoted fluence is about 12-14 Mrad(Si), not tens.
- E-06: the 5-7 % Tc change and 0.009 dpa quoted from [34] could not be checked from its abstract (Cannot Evaluate).
- E-04: no fluences are given for "several hundred megarad"; a rough estimate for the fluences in the abstract of [28] is thousands of Mrad or more.
- E-07: the abstract of the cited neutron study reports Jc degradation of up to 30 % at 6-14 T [C-003].
- Caption normalization currents do not match Fig. 4d or the extent of the Fig. 5b sweeps and are not explained.

## 6. References

[11] and [32] support their use. [34] supports the fluence and a small Tc change, but not unchanged Jc. [28], read as an abstract, supports improvement under He ions but not the quoted dose. [29], [40] and [42] could not be read.

## 7. Methods

Sound: a control group; two transport codes; vector figures that let points be read back. Gaps: unmeasured fluence; unstated simulation settings; two devices per group apparently on separate chip halves; no repeatability figure; normalized-only optical data; analysis rules and exclusions not given; warm irradiation with bias state unstated; no data or code statement.

## 8. What would settle the open questions

The first two items are the smallest set that addresses the largest problems (there is no Critical finding).

1. Measure the alpha flux at 8.5 mm with a calibrated detector and restate dose and dpa with uncertainties.
2. Report absolute count rate at fixed monitored power, before and after, for all four devices.
3. Recompute Figs. 5c,d from the raw sweeps, state the rules, and correct the axis labels.
4. Repeat cooldowns to give repeatability for Tc and Isw, and add devices with controls from the same chip half.
5. Irradiate cold and biased, and with protons.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 8.49 Mrad in NbN | established in part |
| B-02: 5.67e-7 dpa | established in part |
| C-01: no degradation of Tc, Isw, Ir | established in part |
| D-06: no dark-count degradation | established |
| D-07: no photon-count degradation | established in part |
| E-01: resilience at multi-Mrad | established in part |
| E-02: use in radiation environments | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | unirradiated controls | 1 | Partially Supported | Minor | High |
| A-02 | fluence 1.27e12 | 2 | Unsupported | Major | Medium |
| A-03 | SRIM energy approximation | 1 | Supported | none | Medium |
| B-01 | 8.49 Mrad | 2 | Partially Supported | Major | Medium |
| B-02 | 5.67e-7 dpa | 1 | Partially Supported | Major | Medium |
| B-03 | primary/electron split | 1 | Supported | none | Low |
| B-04 | Ed sensitivity | 1 | Unsupported | Minor | High |
| B-05 | damage peak in sapphire | 1 | Supported | none | High |
| B-06 | simulation explains stability | 2 | Partially Supported | Minor | Medium |
| C-01 | no Tc, Isw, Ir degradation | 2 | Partially Supported | Major | Medium |
| C-02 | Tc drop within variability | 2 | Partially Supported | Major | Medium |
| C-03 | currents within control range | 1 | Contradicted | Minor | High |
| C-04 | I-V, R-T unchanged | 1 | Supported | none | High |
| D-01 | normalized curves overlap | 2 | Supported | none | High |
| D-02 | no DCR increase | 1 | Partially Supported | Minor | High |
| D-03 | DCR slopes | 1 | Supported | none | High |
| D-04 | bias shifts small | 2 | Supported | none | High |
| D-05 | within control range | 2 | Partially Supported | Minor | High |
| D-06 | no dark-count degradation | 2 | Supported | none | Medium |
| D-07 | no photon-count degradation | 2 | Partially Supported | Major | High |
| D-08 | range of bias shifts | 2 | Contradicted | Minor | High |
| E-01 | multi-Mrad resilience | 2 | Partially Supported | Major | Medium |
| E-02 | use in radiation environments | 2 | Partially Supported | Major | Medium |
| E-03 | tens of Mrad(Si) | 1 | Partially Supported | Minor | Medium |
| E-04 | He+ several hundred Mrad | 2 | Unsupported | Minor | Low |
| E-05 | He+ preserved or improved | 1 | Supported | none | Medium |
| E-06 | neutron Tc change | 1 | Cannot Evaluate | Minor | Medium |
| E-07 | neutron Jc unchanged | 1 | Contradicted | Minor | Medium |
| E-08 | semiconductor DCR | 1 | Supported | none | High |
| E-09 | NbTiN particle detection | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Anisimova et al. 2017 [11] | full_text | confirmed |
| C-002 | Azzouz et al. 2012 [32] | abstract | confirmed |
| C-003 | Gregshammer et al. 1988 [34] | abstract | confirmed |
| C-004 | Batson et al. 2024 [28] | abstract | confirmed |
| C-005 | Images Scientific web page [40] | none | unverified |
| C-006 | NASA lesson 824 [42] | none | unverified |
| C-007 | Incalza thesis 2023 [29] | none | unverified |

## Appendix C: Limits of this review

- No supplementary material, data or code exists to check.
- [29], [40], [42] could not be opened; [28], [32], [34] were read as abstracts; [11] as a preprint, in part.
- The source's rating convention (activity or forward emission) could not be checked; I-1 depends on it.
- Point values were read from the PDF's vector graphics; the Fig. 5 recomputation assumes the plotted points are the data used.
- The checklist's technique items are unverified judgement; stopping-power and dpa checks are analytic estimates from recalled constants.
- SRIM and Geant4 were not rerun.
