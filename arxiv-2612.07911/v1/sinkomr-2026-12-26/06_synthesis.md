# Review of "From Multi-Domain to Canted Single-Domain States for Efficient GHz Operation: Exchange Bias in Magnetoelectric Antennas"

| | |
|---|---|
| Paper | arXiv:2612.07911v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (claude.ai/code cloud session) 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds MnIr exchange bias to the FeGaB stack of GHz thin-film bulk acoustic resonator (FBAR) magnetoelectric antennas and compares 26 such devices with 26 without it. It shows that the unpatterned stack gains a unidirectional anisotropy and a higher zero-field ferromagnetic resonance, that released devices differ in domain contrast, and that the biased set has a higher resonator Q at wide anchors and a 2–4 dB stronger signal at a horn antenna. It does not establish the more than tenfold rise in effective electromechanical coupling or the sixfold figure-of-merit record. The main reason: the coupling is computed as proportional to a fitted static capacitance that, for the biased devices, is 27–35 pF, five to seven times what a 200 µm disc on 500 nm of AlN can have (about 5 pF). The attribution of the signal to magnetoelectric radiation also lacks a non-magnetic control.

**In plain language.** The authors built tiny antennas that turn vibrations into radio waves, with and without an extra magnetic "pinning" layer. The pinned ones do send a somewhat stronger signal in their test set-up. The much larger improvement reported for how well electrical energy turns into vibration comes from a circuit model that gives a physically implausible value for one of its parts. It has also not been shown that the signal comes from the magnetic film and not from the wiring around it.

## 2. What the paper establishes

- A clear exchange bias in the unpatterned stack, seen both in loops and as a field-direction splitting in FMR, and a zero-field FMR shift from about 1.85 to 2.70 GHz by Kittel extrapolation (A-05), at a small damping cost (A-06). The 60 nm thickness study (A-08) is internally consistent.
- The released film without bias breaks into domains with an easy axis along the anchor, consistent with its stress estimate (B-02, B-03). Imaging released devices directly is well suited to the question.
- At 40 and 60 µm anchors the mean Q is 866 against 441, and Q rises with anchor width only in the biased set (D-04, D-05). Q follows from the measured peak width and does not suffer from the capacitance problem.
- Stated thicknesses give 22 % less FeGaB (C-07); the radiation peak sits at the parallel resonance (D-07); mismatch loss is small (C-09); the small resonance downshift is plausible (C-05).
- A search found no earlier exchange-biased FBAR magnetoelectric antenna (E-03, low confidence).

## 3. Main problems

### 3.1 Critical

#### I-1: The coupling increase and the figure-of-merit record rest on an implausible capacitance (C-04, D-01, D-02, D-03, E-01)

**Fact from the paper.** Tables S1 and S2 give median C0 of 26.9–35.0 pF (biased) and 1.3–5.1 pF (unbiased) for devices with the same disc diameter and AlN thickness. **Calculation.** ε0·εr·A/t with εr = 9–10.5 (assumed) is 5.0–5.8 pF. kt² = (π²/8)·Cm/C0, and kt²/C0 differs only about twofold between the sets; the rest of the tenfold ratio follows C0. The motional resistance ratio of 100–1000 follows it too.

**Hypothesis.** The biased devices have a parasitic the circuit lacks. With 0.62 nH in series, a circuit with C0 = 5.3 pF and kt² = 2.2 % reproduces the paper-type |Z11| curve to within 1.2 Ω and has the same minimum |S11|. This rests on a trace rebuilt from values read off Fig. 5d, not on the authors' data. It has a weak point: the unbiased devices, of the same design, show about the expected reactance (about 5.5 pF), so the extra element would have to be specific to the biased devices, and another cause would give a different number. The nearly resistive background of the biased device is visible in Fig. 5b and 5d, so the anomaly is in the measurement as well as the fit. (The unbiased C0 at 10 µm anchors, 1.3 pF, is also below geometry.)

**The authors' likely replies.** The fits have R² above 99 %, and §2.7 reports that rebuilt impedances reproduce the minimum |S11| within about 1 dB. Neither tests C0: the alternative circuit matches both. The series resonance, which sets the coupling, is not observed; the fitted circuit itself predicts only a 0.1 Ω change there. **Falsified if** de-embedded complex impedance over a wide span shows a 30 pF capacitance and both resonances where Table S1 puts them (the two circuits differ strongly near 1 GHz).

Consequently the effective coupling (D-01), the loss reading of Rm (D-02), the ΔE-effect explanation (D-03), the sixfold product (E-01) and the statement that the fit confirms the parameters (C-04) do not stand.

#### I-2: The link "domain state governs coupling" is not tested (E-04)

The two sets differ in domain contrast, but also in layer count, FeGaB thickness, MnIr and Cu content, total metal and stress. No measurement changes the domain state of one device and follows coupling or loss, and the coupling difference itself falls with I-1. A field-controlled test on the same devices would address it.

### 3.2 Major

#### I-3: The signal difference is not shown to be magnetoelectric radiation (C-06, C-08)

**Fact.** Fig. 6e shows 2–4 dB more received signal at every width. No non-magnetic control, field dependence or feed check is reported; the group's earlier work used a non-magnetic control device [C-001]. **Calculation.** For a radiator of radius 100 µm at 2.6 GHz (ka = 5.45e-3) with Q = 944, the small-antenna bound allows at most about −36 dBi, against −17.6 dBi quoted. The bound is met only if the radiating structure has a radius of at least about 0.4 mm, so pads, ground loop or probe take part. That does not by itself exclude magnetic excitation of those currents, but it means "gain of the antenna" includes them. **Hypothesis.** Part of the difference is electric radiation or coupling that changes with the metallic content and series resistance of the stacks. A dummy stack with matched sheet resistance, or S21 under a saturating field, would decide it.

#### I-4: Device FMR is inferred from unstressed films (C-03)

The paper's released films carry a stress anisotropy field of roughly 380–530 Oe (from its own K_me), against 29–61 Oe that set 1.85 and 2.70 GHz. **Estimate (hypothesis,** uniform uniaxial stress): released-film resonances of about 6.5 and 8 GHz, falling to about 2–2.5 GHz if the net anisotropy field is ten times smaller. The statement that the biased device operates near FMR needs device-level FMR, which §3 lists as future work.

#### I-5: The canted state and its layer structure are not demonstrated (B-04, B-05, B-07)

Kerr imaging shows no domains in the top layer of the biased disc (this stands), but no angle is extracted and buried layers are not seen. With K_me/K_eff = 12, a single-domain energy balance gives a canting of about 3° from the anchor (sin θ = H_EB/(H_σ − H_u) ≈ 28/500), not the large canting drawn. §2.3 notes that stress relaxes unequally along and across the anchor, so the net anisotropic stress may be much smaller (about sevenfold smaller would give 45°); the paper does not give it. Fig. 4f, along the annealing direction, resembles a hard-axis loop.

#### I-6: Domain-wall loss removal is not isolated (D-06)

The Q data stand; the loss channel behind them is not measured. Q of the unbiased devices with and without a saturating field would test it.

#### I-7: The general conclusion is wider than the evidence (E-05)

Exchange bias as a design parameter is a reasonable hypothesis supported in part; the needed matched control is named by the paper itself as a next step.

## 4. Minor and cosmetic points

- §2.4 disagrees with Fig. 5: "approaching −50 dB" against about −19 dB (C-01); "∼7 dB" against about 3 dB (C-02); |Z| peak "∼58 Ω" against about 70 Ω; NEB dip 2.605 against about 2.587 GHz.
- The separately switching step in Fig. 1a is one layer's worth, not two (A-01); after negative saturation one layer is reversed at zero field (A-02).
- H_EB is 29 Oe in §2.1 and about 19 Oe for the 60 nm bilayer in Fig. S1b (A-03).
- Neutral-axis positions in S4 do not follow from Eq. S3: −75.5 and −57.6 nm, giving average stresses near 208 and 259 MPa (B-01).
- The multidomain reading of the antiparallel linewidth (A-07), the remanence statement for both directions (B-06) and the larger-torque statement (B-08) are not shown.
- Ref. 19 does not report a coupling improvement (E-07). Ref. 11 used Al2O3 spacers, not SiO2 (E-06).
- Ref. 26's 48 Oe could not be checked (A-04).
- "Reaches the level of the 3 × 3 array" compares different set-ups (E-02). The abstract of ref. 8 [C-002] implies single elements near −27 dBi there, against −18 dBi in ref. 11 [C-001] and −20.6 dBi here. No conclusion rests on it; it needs a caveat.
- The "only 7 %" damping penalty holds (about 5–12 % over common fit ranges, read from Fig. 1) but has no uncertainty (A-06).
- The fitted linewidth is a full width at half maximum, called peak-to-peak (§4.2, S5).
- Reference list: the DOI record at ref. 38's volume and number is by J. McCord [C-012], and the record at ref. 35's has a different first author [C-011].

## 6. References

Ref. 11 supports the comparison values but not the SiO2 attribution. Refs. 8, 9 (gain only), 13, 45 match at abstract level. Ref. 19 supports the sensor statements but not the coupling statement. Ref. 26 (48 Oe), ref. 44 (14 %) and ref. 9's kt² and Q could not be checked.

## 7. Methods

Equivalent-circuit extraction: no de-embedding or geometry check, the weak point of the paper. Gain: a same-bench comparison with a consistent ordering at all widths, but no control. FMR and VSM: clear shift and asymmetry, no uncertainties. Kerr imaging: well suited, top layer only. Statistics: appropriate tests; exclusions and wafer replication not stated. Data on request only.

## 8. What would settle the open questions

Most decisive first; the first three are the smallest set for the Critical findings.

1. Open/short de-embedded complex impedance over a wide span, with C0 compared with geometry and fs shown.
2. A non-magnetic or unpinned dummy stack of matched thickness and sheet resistance, measured the same way.
3. Coupling, Q and S21 of the same devices under a saturating and a reorienting field.
4. Released-device FMR; vector Kerr maps with angles; a macrospin or micromagnetic model with the anisotropic stress.
5. Uncertainties, a second wafer per stack, counts of excluded devices, far-field check, raw S-parameter files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: FMR 1.85 to 2.70 GHz (stacks) | established |
| A-06: only 7 % more damping | established |
| B-04: canted single-domain state | established in part |
| C-06: 2–4 dB more radiation gain | established in part |
| C-07: 22 % less FeGaB | established |
| D-01: coupling up more than tenfold | not established |
| D-04: Q doubles at wide anchors | established |
| E-01: sixfold coupling–Q product | not established |
| E-03: first exchange-biased FBAR ME antenna | established |
| E-04: domain state governs coupling and loss | not established |
| E-05: design parameter for bias-free antennas | established in part |

## Citation verification

Partial. Records were checked by identifier; two sources were read in full as published (C-001, C-010), one as a preprint (C-005), and others at abstract level (C-002 to C-004, C-006 to C-009). Unverified: C-009 (ref. 44), C-011 and C-012 (record only). No Critical finding rests on an outside source.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two-step reversal | 1 | Contradicted | Minor | Medium |
| A-02 | Zero-field alignment | 1 | Partially Supported | Minor | Medium |
| A-03 | Exchange-bias field of the stack | 1 | Partially Supported | Minor | High |
| A-04 | Prior FeGaB exchange bias | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Zero-field FMR of the stacks | 2 | Supported | none | Medium |
| A-06 | Damping penalty | 1 | Supported | none | Medium |
| A-07 | Antiparallel branch state | 2 | Unsupported | Minor | Medium |
| A-08 | Thickness choice | 1 | Supported | none | High |
| B-01 | Average film stress | 1 | Contradicted | Minor | High |
| B-02 | Direction of stress relief | 2 | Supported | none | Low |
| B-03 | NEB domain state | 2 | Supported | none | Medium |
| B-04 | Canted single-domain state by MOKE | 2 | Partially Supported | Major | Medium |
| B-05 | Exchange bias holds the canting | 2 | Unsupported | Major | Medium |
| B-06 | Remanence in both directions | 1 | Unsupported | Minor | Medium |
| B-07 | Layer-by-layer configuration | 2 | Unsupported | Major | Medium |
| B-08 | Larger initial torque | 2 | Unsupported | Minor | Medium |
| C-01 | Representative S11 depth | 1 | Contradicted | Minor | High |
| C-02 | Representative transmission advantage | 1 | Contradicted | Minor | High |
| C-03 | Operation near FMR | 3 | Unsupported | Major | Medium |
| C-04 | Reliability of MBVD parameters | 2 | Unsupported | Major | High |
| C-05 | Downshift of resonance | 1 | Supported | none | Low |
| C-06 | Gain increase of EB antennas | 3 | Partially Supported | Major | Medium |
| C-07 | Less magnetostrictive material | 1 | Supported | none | High |
| C-08 | Gain originates in the magnetic stack | 3 | Unsupported | Major | Medium |
| C-09 | Mismatch loss at f_p | 1 | Supported | none | Low |
| D-01 | Tenfold coupling increase | 3 | Unsupported | Critical | High |
| D-02 | Motional resistance | 2 | Unsupported | Major | High |
| D-03 | Magnetoelastic enhancement of coupling | 3 | Unsupported | Major | Medium |
| D-04 | Quality factor doubles at wide anchors | 2 | Supported | none | Medium |
| D-05 | Anchor-width trend of Q | 1 | Supported | none | High |
| D-06 | Domain-wall loss removed | 2 | Unsupported | Major | Medium |
| D-07 | Radiation peak at f_p | 1 | Supported | none | Medium |
| E-01 | Sixfold figure of merit | 3 | Unsupported | Critical | High |
| E-02 | Gain against earlier antennas | 2 | Partially Supported | Minor | Medium |
| E-03 | First exchange-biased FBAR ME antennas | 2 | Supported | none | Low |
| E-04 | Domain state governs coupling and loss | 3 | Unsupported | Critical | Medium |
| E-05 | Design parameter for bias-free antennas | 2 | Partially Supported | Major | Medium |
| E-06 | NEB design attributed to ref. 11 | 1 | Contradicted | Cosmetic | High |
| E-07 | Exchange bias and coupling, cited support | 2 | Unsupported | Minor | Medium |
| E-08 | Miniaturization by acoustic resonance | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. X. Nan et al., doi:10.1038/s41467-017-00343-8 | full_text | confirmed |
| C-002 | B. Luo et al., doi:10.1002/adfm.202403244 | abstract | confirmed |
| C-003 | X. Liang et al., doi:10.1002/adem.202300425 | abstract | confirmed |
| C-004 | M. Liu et al., doi:10.1002/adfm.201002485 | abstract | confirmed |
| C-005 | L. Thormählen et al., doi:10.1063/5.0196637 | full_text | confirmed |
| C-006 | J. Lou et al., doi:10.1063/1.2804123 | abstract | confirmed |
| C-007 | M. Ma et al., doi:10.1109/LAWP.2024.3360947 | abstract | confirmed |
| C-008 | J. McCord et al., doi:10.1103/PhysRevB.70.094420 | abstract | confirmed |
| C-009 | J. Kaitila, doi:10.1109/ULTSYM.2007.43 | abstract | unverified |
| C-010 | B. Spetzler et al., doi:10.1038/s41598-021-84415-2 | full_text | confirmed |
| C-011 | X. Mao et al., doi:10.1016/j.jmmm.2020.166853 | metadata | unverified |
| C-012 | J. McCord, doi:10.1088/0022-3727/48/33/333001 | metadata | unverified |

## Appendix C: Limits of this review

- No raw S-parameters, loops or device-level fits were available; values from figures are read from rendered pages.
- The parasitic-inductance calculation uses a reconstructed trace and illustrates non-uniqueness; it is not a re-fit of the authors' data.
- AlN permittivity is assumed (9–10.5); pad capacitance adds to, but is unlikely to supply, the 20–30 pF excess (judgement).
- Paywalled: refs. 8, 9, 26, 44, 45 and others, read at abstract level. Publisher requests returned 403; one repository was blocked by the session's network policy.
- The novelty search was limited.
- One model did Phases 0–6; Phase 7 is a separate context of the same model.
