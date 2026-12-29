# Review of "Circuit model for gate-induced excitation of quantum Hall edges tuned by DC gate bias"

| | |
|---|---|
| Paper | arXiv:2611.25332v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a DC bias on a metal gate changes how that gate launches signals into a quantum Hall edge: with the electrons under the gate depleted, the response rises linearly with frequency and the pulse looks like a derivative; with them present, the response saturates and the pulse has a single main lobe. These observations hold, and the ratio of gate to contact excitation follows a simple single-pole high-pass curve well. The circuit interpretation is weaker. The ratio is taken to isolate the gate excitation, but in the paper's own circuit the gate also loads the contact-excited reference, and that does not cancel. The single lumped capacitor is used at phases that are not small, and although a large gate coupling is clearly measured, its agreement with a full-area parallel plate does not by itself confirm the model.

**In plain language.** The experiment shows clearly that a voltage on a small metal strip can switch how it sends signals along the edge of a special two-dimensional electron system. The paper explains this with a one-capacitor circuit. The explanation may be roughly right, but the steps linking the data to the capacitor value have gaps.

## 2. What the paper establishes

- The gate-excitation spectrum changes sharply between −0.1 and −0.2 V (B-05), and the pulse changes from bipolar to mainly single-lobe between −0.4 and +0.4 V (B-06).
- Ohmic transmission falls with frequency and is lower when the 2DEG lies under the excitation gate (B-01, B-03, B-04).
- Below pinch-off the gate-to-contact ratio is linear in frequency and its slope follows the Hall resistance; the product A C_g is about constant with field (C-05, D-03, D-04, D-05).
- At +0.4 V the single-pole fits reproduce from the plotted data (D-01).
- Method strengths: direct coupling is removed with a reversed-field null, which keeps the wiring and removes the edge signal (A-05); contact injection is used as an in-situ reference; the propagation error of that reference is estimated (C-01); and measurements span ten magnetic fields.

## 3. Main problems

No finding is rated Critical.

### 3.2 Major

#### I-1: The normalisation does not remove the gate's loading (C-04)

The paper takes both transmissions at the same V_off because the gate screens both. In the single-node circuit used for Eq. (3), a gate drive gives iωτ/(1+iωτ) and a wave passing the grounded gate gives 1/(1+iωτ), with τ = C_gZ0. Their ratio is Aωτ, a straight line, not the saturating Eq. (4). The measured screening, from Fig. 2(a), follows 1/|1+iωτ| to about 20 MHz and is weaker above. The cited circuit paper's lumped matrix, written for two coupled channels, has the same two factors [C-001]. A lossless distributed gate would instead not attenuate the passing wave and would give |2 sin(ωτ/2)| for the ratio (our derivation). So the measured ratio is real, but equating it to the bare gate efficiency is not established. With the depleted-gate ohmic trace as reference, Eq. (4) still fits at 2 T but gives C_g ≈ 1160 fF instead of about 670 fF, with A falling so that A C_g is unchanged (that path is about 100 µm longer, so this shows sensitivity rather than a better value). Resolution: fit one circuit to the gate and ohmic transmissions together.

![Screening of the ohmic reference and its effect on the ratio](figures/screening.png)

*Left: the contact-excited signal is attenuated when the 2DEG is under the gate. Right: if that attenuation were the node model's own, the ratio would be the dashed straight line. Redrawn by the reviewer at B = 2 T from curve coordinates in Figs. 2(a) and 2(b) of Sugizaki et al., arXiv:2611.25332v1, with model curves added (τ = 8.67 ns).*

#### I-2: A lumped capacitor outside its stated range, and what "a single circuit" then means (C-06, E-05)

With 658 fF and 12.9 kΩ, ωτ reaches 2.7 at 50 MHz. The cited circuit paper says, for coupling between two channels, that the lumped approximation breaks down when the phase along the coupled region is not small [C-001]. The single pole nevertheless fits better than the lossless distributed form (r.m.s. residual 0.014 against 0.045 at 2 T), so it is a good empirical description of the ratio. It covers +0.4 V (systematically off at 5 T) and, as a straight line, −0.4 V; it does not cover −0.1 V. Resolution: a distributed model with loss for this gate, tested on magnitude and phase.

#### I-3: The capacitance comparison does not validate the model (D-02, E-02)

The low-frequency slope of the ratio gives A C_g of about 630 fF without using the fitted saturation, so a large coupling, far beyond a narrow edge strip, is measured. What is less secure is the value of C_g and the picture behind it. The fitted 658 ± 108 fF is close to 732 fF for the whole 20 µm × 50 µm gate. The cited edge-plasmon work ties the capacitance per length to the width of the edge channel [C-001], set in a gated sample by the innermost incompressible strip [C-002]. Full-area coupling corresponds to a 50 µm width and a velocity of about 2 km/s, very low for a gated edge (compare 280–430 km/s for a weakly screened gate-defined edge [C-003]). The paper does not say how the interior of a quantum Hall region charges, and no filling-factor dependence is seen. Since C_g also depends on the normalisation (I-1), the numerical agreement should not be read as confirmation. Resolution: vary gate length and width, or measure the delay through the gate.

#### I-4: "Proportional to the input" is not shown (B-07, E-03)

No input waveform is drawn. At the fitted τ ≈ 8.7 ns a 5 ns pulse would be partly differentiated (falling to 0.56 of the step, then swinging to −0.44), and the +0.4 V trace has a weak opposite-sign baseline after the main lobe. The supported statement is a change from bipolar to mainly single-lobe. A shorter coupling time constant below pinch-off can explain this qualitatively, but no waveform is calculated. Resolution: overlay the input through the same chain and the model prediction.

## 4. Minor and cosmetic points

- Below pinch-off only A C_g = 55.8 fF is measured; C_g = 58 fF assumes A is unchanged. That is plausible (A would have to fall to about 0.09 to remove the difference) but should be repeated where the conclusions state different capacitances (D-06).
- What separates the two waveform types, ωC/σ_xy, is already in the lumped expression of the paper's ref. 20; the novelty statement should say what is new (A-02).
- Equal input-line transmission is assumed without calibration (C-02).
- The 31.2 % propagation bound cannot be checked because the 5 T ohmic data are not shown (C-03).
- The −0.1 V explanation by drive-dependent capacitance is untested; a 40 mV amplitude reaches −0.14 V, short of the stated pinch-off (E-04).
- The quoted ± on C_g is scatter across fields, not a measurement uncertainty, and the fit range is not stated (D-01).
- Fig. 2(c) shows 11 offsets while its caption calls it the data of Fig. 2(b), which shows 6.

## 6. References

Ref. 20 supports the lumped expression only with a small-phase condition. Ref. 9 (abstract only) supports gate effects on edge magnetoplasmons and places the gated mode on the innermost incompressible strip. Refs. 10, 12, 13 and 18 support derivative-like gate response. The preprint of ref. 14 does not describe a derivative waveform. Refs. 16 and 17 show single-lobe optical responses without stating proportionality. Ref. 19 covers edge dissipation, not charge puddles; ref. 15 covers puddles. Ref. 21 (permittivity handbook) was not opened. All but ref. 9 among the deep-dived sources were read as arXiv copies.

## 7. Methods

- Transmission with reversed-field subtraction: a sound null; no line calibration.
- Ohmic normalisation: a useful idea; gate loading not handled (I-1).
- Circuit fit: good description at 1–4 T; validity and fit range not addressed (I-2).
- Capacitance benchmark: large coupling supported; C_g and whole-area coupling not secured (I-3).
- Time domain: clear contrast; no input or model overlay (I-4).
- Statistics and data: field-to-field spread only; one device shown; data on request.

## 8. What would settle the open questions

1. A joint fit of one circuit, including the gate's action on a passing wave, to complex gate and ohmic transmissions at all biases (I-1, I-2).
2. Devices with different gate length and width, or a delay measurement through the gate (I-3).
3. Input pulse and model waveforms overlaid on time traces at several offsets (I-4).
4. An independent value of A below pinch-off, for example from higher-frequency data (D-06).
5. A drive-power series at −0.1 V (E-04).

No finding is Critical; items 1–3 address the main Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: the gate spectrum changes across pinch-off | established |
| B-06: derivative-like at −0.4 V, pulse-like at +0.4 V | established |
| B-07: response becomes proportional to the input | established in part |
| D-02: fitted capacitance matches the device structure | established in part |
| E-05: one circuit with two capacitances describes both regimes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Both waveform types reported earlier | 1 | Supported | none | Medium |
| A-02 | Deciding factor unclear | 2 | Partially Supported | Minor | Medium |
| A-03 | Ohmic excitation proportional | 1 | Supported | none | Medium |
| A-04 | Pinch-off −0.15 V | 1 | Supported | none | Medium |
| A-05 | Crosstalk subtraction | 1 | Supported | none | High |
| B-01 | Ohmic transmission falls with f | 1 | Supported | none | High |
| B-02 | Fall from wiring and dissipation | 1 | Supported | none | Medium |
| B-03 | Ohmic differs across pinch-off | 1 | Supported | none | High |
| B-04 | Due to gate screening | 1 | Supported | none | Medium |
| B-05 | Gate spectrum changes across pinch-off | 2 | Supported | none | High |
| B-06 | Pulse-like and derivative-like traces | 1 | Supported | none | Medium |
| B-07 | Becomes proportional to input | 2 | Partially Supported | Major | Medium |
| C-01 | Propagation ratio near one | 1 | Supported | none | Medium |
| C-02 | Equal wiring | 1 | Unsupported | Minor | High |
| C-03 | 31.2 % bound | 1 | Cannot Evaluate | Minor | High |
| C-04 | Same-V_off ratio handles screening | 2 | Unsupported | Major | High |
| C-05 | T_r linear below, saturating above | 1 | Supported | none | High |
| C-06 | Lumped transfer function | 2 | Partially Supported | Major | Medium |
| D-01 | A and C_g values | 2 | Supported | none | High |
| D-02 | C_g matches geometry | 2 | Partially Supported | Major | Medium |
| D-03 | Linear limit | 1 | Supported | none | High |
| D-04 | Slope follows Hall plateaus | 1 | Supported | none | High |
| D-05 | A C_g = 55.8 fF | 1 | Supported | none | High |
| D-06 | C_g ≈ 58 fF, tenfold smaller | 2 | Partially Supported | Minor | Medium |
| E-01 | Depleted: edge coupling only | 1 | Supported | none | Medium |
| E-02 | Undepleted: whole area couples | 2 | Partially Supported | Major | Medium |
| E-03 | Capacitance explains both observations | 2 | Partially Supported | Major | Medium |
| E-04 | −0.1 V from drive dependence | 2 | Unsupported | Minor | High |
| E-05 | Single equivalent circuit | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hashisaka et al., PRB 88, 235409 (2013) | full text | confirmed |
| C-002 | Kumada et al., PRB 84, 045314 (2011) | abstract | confirmed |
| C-003 | Kamata et al., PRB 81, 085329 (2010) | full text | confirmed |
| C-004 | France et al., PRL 135, 066203 (2025) | full text | confirmed |
| C-005 | Jeong et al., arXiv:2603.29234 | full text | confirmed |
| C-006 | Matsuura et al., APL 112, 063104 (2018) | full text | confirmed |
| C-007 | Kamata et al., PRResearch 4, 033214 (2022) | full text | confirmed |
| C-008 | Kamiyama et al., PRResearch 4, L012040 (2022) | full text | confirmed |
| C-009 | Kamiyama et al., APL 122, 202103 (2023) | full text | confirmed |
| C-010 | Kumada et al., Nat. Commun. 4, 1363 (2013) | full text | confirmed |
| C-011 | Frigerio et al., Commun. Phys. 7, 314 (2024) | full text | confirmed |
| C-012 | Johnson and Vignale, PRB 67, 205332 (2003) | full text | confirmed |
| C-013 | Kumada et al., PRB 101, 205205 (2020) | full text | confirmed |

## Appendix C: Limits of this review

- Ref. 9 was read as an abstract only; the other sources were read as arXiv copies, not the published versions. Refs. 1–7 (background, records checked only) and ref. 21 (not opened) are not relied on by this review.
- No search for prior work beyond the paper's references and a few web searches.
- Numbers extracted from the vector figures are the reviewer's readings of plotted curves, not the authors' data. Refits are unweighted least squares on magnitudes.
- No supplementary material exists. Phase and raw data are not available.
- The node-model argument of I-1 assumes the single-node circuit of Fig. 3(c) applies to a wave passing the gate, with the gate at AC ground.
