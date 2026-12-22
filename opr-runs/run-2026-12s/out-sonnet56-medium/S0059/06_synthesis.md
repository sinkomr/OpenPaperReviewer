# Review of "Interfacial Orbital Rashba Edelstein Effect Identified in CoO/Cu/Pt Trilayers"

| | |
|---|---|
| Paper | arXiv:2610.34292, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports angle-dependent magnetoresistance of CoO/Cu(t)/Pt and concludes that orbital current comes from an orbital Rashba–Edelstein effect at Cu–O bonds on the CoO/Cu interface. The raw data show a clear result: inserting Cu reverses the hysteretic signal of CoO/Pt and, at larger thickness, the sinusoidal one (B-03, B-05). This fits a second, Cu-related contribution, and outside torque work supports a Cu/CoO interfacial source. The stronger statements are not established. Nothing measured probes Cu–O bonding (E-02). No control isolates the CoO/Cu interface (E-01). The thickness trends rest on resistances that are not reported (C-01).

**In plain language.** Adding a thin copper layer between a magnetic oxide and platinum flips an electrical signal, and the data show that well. The explanation offered, chemical bonds between copper and oxygen at one particular interface, is reasonable but was not measured. Some trends depend on numbers the paper does not give.

## 2. What the paper establishes

- Epitaxial CoO with misfit dislocations at the Cu interface, and no oxide layer visible in Cu within EELS resolution (A-05, A-06, A-07, A-08).
- Smooth interfaces for the two XRR samples (A-02); in-situ growth (A-01); current reversal to remove thermal voltages (B-01).
- Raw angular scans in both sweep directions for eight Cu thicknesses, showing the sign reversals (B-03, B-05) and near-cancellation of the sinusoidal term at 2–3 nm (C-03).
- A second contribution of opposite sign to the Pt spin Hall response once Cu is present (F-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Cu–O bonding is not measured, and the cited theory is for another geometry (E-02, E-05)

The conclusion says the experimental results point to Cu–O² bonds. The only interface chemistry is elemental EELS (Fig. S2), which finds no oxidation and cannot show bonding. The paper argues by elimination (surface oxide excluded, pure Cu inactive), which motivates Cu–O hybridisation but does not observe it. The cited prediction [22] computes oxygen on a free Cu(111) surface, not CoO/Cu [C-002]. Ref. [36] reports from XPS that oxygen binds preferentially to Co near the CoO interface [C-003]. Cu L-edge fine structure or XPS/XAS on ultrathin Cu/CoO would decide it.

### 3.2 Major

#### I-2: The CoO/Cu interface is not isolated (E-01, E-03, E-04, C-04)

Every device has both the CoO/Cu and Cu/Pt interfaces and a Pt layer. Covering Cu with Pt argues against a surface oxide, not against dislocations, residual oxygen or conversion in Pt. Ref. [17] makes a metallic Cu/Pt interface or pure Cu unlikely sources, but neither is tested in these devices [C-004]. Outside torque work on protected Cu/CoO stacks makes the interface attribution plausible [C-003]. An oxygen-free spacer at CoO/Cu and a non-SOC cap would test it.

#### I-3: Thickness trends and the spin/orbital separation depend on unreported resistances (B-06, C-01, C-09)

In ohms the hysteretic branch separation falls from tens of mΩ at 1–3 nm to about 14 mΩ at 6 nm and 3 mΩ at 25 nm (Fig. S1). Fig. 3 shows a rise only after division by R̄xx, which is not given; 5 nm is missing. With sheet resistances from the paper's own model the hysteretic ratio peaks near 4 nm (reviewer's estimate, sensitive to the resistances). Between 4 and 6 nm the figure implies a roughly 6.5-fold drop in R̄xx, against 1.9-fold in the model. Whether the plotted hysteretic amplitude is the full step or half of it is not stated. No spin part and orbital part are fitted. The preprint of [21] regards the sinusoidal term as likely non-magnetic [C-001]. A table of R̄xx and amplitudes would settle it.

#### I-4: Prior work on the Cu/CoO interface is not engaged (E-07)

The paper calls the interface's role open. Ref. [36], which it cites only for another point, already attributed an orbital Rashba–Edelstein effect to Cu/CoO, including in a SiN-protected stack, from torque measurements [C-003].

#### I-5: Application statements go beyond the devices studied (F-01, F-02, F-04)

No replicate or ageing data support "reproducible and stable"; the only stated temperature is 200 K. No source efficiency is extracted. All devices contain Pt, so independence from spin–orbit coupling and conversion is untested.

## 4. Minor and cosmetic points

- B-07: the abstract announces longitudinal changes, but no longitudinal data are shown; the word can be dropped or the data added.
- C-02: saturation is read from two thicknesses (6 and 25 nm) and the current share changes too little to explain the trend.
- A-03, A-04: structural checks cover few samples; a small Cu maximum beyond Pt in Fig. S2b is not discussed.
- B-04: the sinusoidal trend is monotonic only to 6 nm.
- C-05, C-06: amplitude ratio differs from the preprint of [21] by about 1.4; the lower resistance is not shown.
- D-01, D-02: current shares assume unoxidised Cu; the "lower estimate" argument conflicts with the measured Pt resistivity.
- E-08: the preprint of [21] concluded the surface origin more firmly than reported.
- F-05: no other cap was tried.
- Cosmetic: Fig. S1 panel h is labelled "d)"; Fig. S2 map reads "Cupper".
- References: [36] does not report the Cu/Pt point it is attached to (A-08); [29] carries a publisher correction, content not read.

## 6. References

[17] supports its use. [21] (preprint read) and [22] support their uses in part. [36] does not support the Cu/Pt sentence, and its relevant findings are not discussed. 38 of 39 records match; the CRC handbook was not checked.

## 7. Methods

Sound: growth in situ, both sweep directions, current reversal, raw traces for all thicknesses, EELS for excluding an oxide layer. Gaps: no R̄xx or description of the decomposition, no interface-selective control or field dependence, no bonding probe, current split not anchored to the devices, no data statement.

## 8. What would settle the open questions

1. Smallest set for the Critical issue: bonding-sensitive spectroscopy (Cu L2,3 ELNES, XPS or XAS) of ultrathin Cu on CoO.
2. R̄xx and both amplitudes in ohms for all eight devices, with the fit procedure.
3. A spacer at CoO/Cu and a light non-converting cap.
4. Field dependence of the trilayer signals; longitudinal scans.
5. Devices between 6 and 25 nm; replicates remeasured after months in air.
6. An efficiency measurement (torque per field or orbital Hall angle).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: sign inversion with Cu thickness | established |
| C-09: spin and orbital disentangled | established in part |
| E-01: OREE at CoO/Cu | established in part |
| E-02: Cu–O bonds shown | not established |
| E-03: solely CoO/Cu | established in part |
| F-01: reproducible, stable, ambient | established in part |
| F-02: efficient sources | established in part |
| F-04: platform without SOC or conversion | established in part |
| F-06: spin and orbital both contribute | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cu and Pt grown in situ | 1 | Supported | none | High |
| A-02 | XRR roughness below 0.4 nm | 1 | Supported | none | Medium |
| A-03 | All samples comparable | 2 | Partially Supported | Minor | High |
| A-04 | Pt cap passivates Cu | 2 | Partially Supported | Minor | Medium |
| A-05 | Epitaxial CoO | 1 | Supported | none | High |
| A-06 | Misfit dislocations at 1.3 nm | 1 | Supported | none | High |
| A-07 | No oxidation at CoO/Cu within resolution | 2 | Supported | none | Medium |
| A-08 | No CuO at Cu/Pt | 1 | Supported | none | Medium |
| B-01 | Current reversal removes thermal voltages | 1 | Supported | none | High |
| B-02 | CoO/Pt reference has two components | 1 | Supported | none | Medium |
| B-03 | Sinusoidal term inverts with Cu thickness | 2 | Supported | none | High |
| B-04 | Monotonic sinusoidal trend | 2 | Partially Supported | Minor | High |
| B-05 | Hysteretic sign reverses with Cu | 2 | Supported | none | High |
| B-06 | Hysteretic amplitude grows with Cu | 2 | Partially Supported | Major | High |
| B-07 | Longitudinal changes | 2 | Unsupported | Minor | High |
| C-01 | Both amplitudes rise to 6 nm | 2 | Partially Supported | Major | Medium |
| C-02 | Saturation reflects current share | 2 | Unsupported | Minor | High |
| C-03 | Sinusoid cancels at 2–3 nm | 2 | Supported | none | High |
| C-04 | Signal dominated by OMR | 2 | Partially Supported | Major | Medium |
| C-05 | Ratio matches CoO/Cu* | 2 | Partially Supported | Minor | Medium |
| C-06 | Comparable ohms, larger ratio | 2 | Partially Supported | Minor | Medium |
| C-07 | OMR stronger than SMR (cited) | 1 | Supported | none | Medium |
| C-09 | Spin and orbital disentangled | 2 | Partially Supported | Major | High |
| D-01 | 82 % and 94 % current in Cu | 2 | Partially Supported | Minor | High |
| D-02 | Shares are lower estimates | 2 | Unsupported | Minor | High |
| E-01 | OREE at CoO/Cu | 3 | Partially Supported | Major | Medium |
| E-02 | Cu–O bonds shown by experiment | 3 | Unsupported | Critical | Medium |
| E-03 | Origin solely CoO/Cu | 3 | Partially Supported | Major | Medium |
| E-04 | CoO/Cu alone sufficient | 3 | Partially Supported | Major | High |
| E-05 | Theory predicts CoO/Cu colossal OREE | 2 | Unsupported | Major | Medium |
| E-06 | Pure Cu gives no large current (cited) | 1 | Supported | none | Medium |
| E-07 | CoO/Cu role is open | 2 | Partially Supported | Major | High |
| E-08 | Previous study left source open | 1 | Partially Supported | Minor | Medium |
| F-01 | Reproducible, stable, ambient | 3 | Partially Supported | Major | High |
| F-02 | Efficient orbital sources | 2 | Partially Supported | Major | Medium |
| F-04 | Platform without SOC or conversion | 3 | Partially Supported | Major | High |
| F-05 | Any cheap cap would work | 2 | Unsupported | Minor | High |
| F-06 | Spin and orbital MR both contribute | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Schmitt et al., preprint of Science 393, 76 | full_text | confirmed |
| C-002 | Go et al., PRB 103, L121113 | full_text | confirmed |
| C-003 | Ding et al., Nat. Commun. 16, 9239 | full_text | confirmed |
| C-004 | Ding et al., PRL 125, 177201 | full_text | confirmed |
| C-005 | Ding et al., PRL 128, 067201 | full_text | confirmed |
| C-006 | Nakayama et al., PRL 110, 206601 | abstract | confirmed |
| C-007 | Vélez et al., PRL 116, 016603 | abstract | confirmed |
| C-008 | Baldrati et al., PRL 125, 077201 (preprint read; correction notice seen) | full_text | confirmed |

## Appendix C: Limits of this review

The published version of [21] and the content of the correction on [29] were not read. Preprint versions were read for [16], [17], [22], [29]. No raw data are available; values from figures carry about ±15 % or the stated reading error. The assessment of R̄xx relies on the paper's resistivity model and a one-square Hall geometry. Background references were checked for record only.
