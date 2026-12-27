# Review of "Supercurrent-controlled magnon transport via suppression of the superconducting gap"

| | |
|---|---|
| Paper | arXiv:2611.11781, v1 |
| Notices on the paper | none found (arXiv listing; Crossref updates for doi:10.1103/jlhg-yy14) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a lossless current in a Nb strip on YIG changes a nonlocal thermal magnon signal passing under it, and attributes this to the current shrinking the superconducting gap. The observation holds: the signal falls by 9–12% at 2–3 K and shows no resolved change in a control with an AlOx spacer. The mechanism and the claimed quantitative agreement do not. The model's data points are normalized by a reference signal B that is not reported and cannot be B as the text defines it, and the model uses a gap-versus-current law that sends the gap to zero at a critical current which the paper's own temperature dependence shows is not behaving as a pair-breaking current.

**In plain language.** The experiment shows that a current in a superconductor can turn down a flow of magnetic waves in the material beneath it. That is a real and interesting result for this device. The explanation offered, and the claim that theory matches the numbers, are not yet shown.

## 2. What the paper establishes

- A clear second-harmonic nonlocal magnon signal (B-01, B-02).
- Magnon-excited quasiparticle voltage in Nb in contact with YIG, absent with AlOx (B-03).
- An even-in-current fall of the magnon signal at 2 and 3 K, many standard errors in size, with the Nb superconducting (C-01, C-05, C-06).
- No resolved change in the AlOx control (C-03), and a negligible Oersted field (A-06).
- The injector heating is calibrated from the critical current and reproduces from the paper's formula (A-05). The Fig. 4b theory curves reproduce from the stated equations and inputs (D-05, D-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The gap-suppression model does not apply to the measured current (D-03, E-01)

Eq. (2), Δ = Δ0 sqrt(1 − Is²/Ic²), closes the gap at Ic. In dirty-limit theory the gap parameter at the depairing current remains a large fraction of its zero-current value (about 0.79 from Eq. (8) of Anthore et al.) [C-001]. The measured Ic(T) follows [1 − (T/Tc)²]^0.50, not the (1 − t)^{3/2} of depairing near Tc [C-002], and the current density (1.1 MA/cm²) is far below the depairing scale of order 30 MA/cm² reported for a Nb film [C-005]. If Ic is set by vortices or weak spots, the gap change at 1.5 mA is far smaller: at Ic/Idp = 0.1, Ginzburg–Landau gives Δ/Δ0 = 0.9993 and M − 1 about 0.001 (BCS density of states; calculation). If Ic were the depairing current, M at 2 and 3 K would be 1.36 and 1.19 with the paper's gap formula, or 1.47 and 1.26 with the standard one (I-3), not far below much of the data; the objection therefore rests on Ic lying well below that current. The paper says Eq. (2) holds only in a limited current range, but still draws quantitative agreement from it. The abstract's mechanism is therefore not shown (E-01). A full Usadel density of states was not computed here and could move these numbers. Resolution: measure Δ and the Nb spin-Hall voltage against current, or compute Idp and the density of states for this film.

#### I-2: The quantitative agreement rests on an unreported normalization (D-01, D-02, D-08)

M = (B − A(Is))/(B − A(0)). Section V takes B from the YIG/AlOx/Nb device, but that signal (about 97 nV at 2 K) is below A(0) = 123.5 nV, so M would be meaningless. Appendix D instead uses a device without Nb at a raised current. Inverting Fig. 4b against Fig. 3 gives B = 152.7, 125.6, 86.6 and 62.7 nV at 2–5 K; these appear nowhere in the paper. The one correction ratio (1.261, at 2 K) has no uncertainty, and a ±5% change in B moves M at a representative 2 K point from 1.53 to between 1.42 and 1.72. At 3 K the points at ±1.5 mA (about 1.49 and 1.35) also lie above the curves for the stated δμ range (1.24–1.28), although the standard gap formula (I-3) would close most of that gap while opening one at 2 K. Resolution: publish B and its uncertainty, with several device pairs.

### 3.2 Major

#### I-3: The gap formula is wrong at low temperature (D-04)

The printed tanh(1.74 sqrt(1 − T/Tc)) gives 0.94 of Δ(0) at T = 0; the standard form is tanh(1.74 sqrt(Tc/T − 1)) [C-003]. Fig. 4b was computed with the printed form; with the standard one, M at maximum current (δμ = 10 µeV) becomes 1.77, 1.43, 1.07, 0.84 in place of 1.56, 1.28, 1.005, 0.83. This helps the 3 K comparison and worsens the 2 K one, so Fig. 4b needs to be redone.

#### I-4: The spin-current formula uses one energy for a thermal signal (D-05)

Eq. (3) is the form used for spin pumping at magnon frequency ω [C-004], with a magnon chemical potential put in place of ħω. The measured signal is driven thermally. With 300 µeV instead of 10 µeV the curves become 1.74, 1.51, 1.20, 0.99.

#### I-5: The control is not matched, and quasiparticles are not probed under current (C-04, E-02)

The AlOx device has a Tc about 2 K higher, so it is further from its critical current at the same Is. Its null does not isolate the interface from effects that set in near Ic. The flat YIG/Nb signal at 4–5 K, near 0.8 of Ic, argues against a generic near-Ic effect but is not decisive, since coupling to Nb is weak there. No measurement shows quasiparticle excitation changing with supercurrent. The narrower statement established is that the magnon signal depends on current in the YIG/Nb device.

## 4. Minor and cosmetic points

- A-03: the damping constants at 2 K and 300 K differ by about one standard error; the 300 K inhomogeneous linewidth is negative.
- B-04: control of the quasiparticle signal by δμ is not tested.
- C-02: the 4 K data show a 2.8 standard-error curvature, so "unchanged" is too strong.
- D-07: the 1–10 µeV range comes from other temperatures and drives.
- D-09: the cause of the high-current mismatch is asserted.
- D-10: the paper's model integral at zero current is larger at 4–5 K than at 2 K, not smaller, and its curves fall to about 0.8 at 5 K (a change of about 3 nV, comparable with the errors). The weak excitation seen in Fig. 2b and the nearly flat 4 K curves still make the lack of a resolved change understandable; the stated model-based reason should be replaced.
- E-03: device efficiency is not assessed.
- Fig. 7 shows an x field about half the sheet-current estimate (0.094 mT); Fig. 6's axis says "Pt injector" and its caption "Pt wire"; Fig. 9's legend says "RF" for the ac current.
- "Decreases monotonically" holds as a trend, not point by point.
- No public data or code.

## 6. References

Refs 20 and 23 support their sentences; 23 does not support Eq. (2). Refs 33 and 34 support their use in part. Ref 29 (source of Eq. (2) as cited) could not be read; nothing here rests on it. Ref 35 was not opened. The record of ref 39 carries a correction notice, not read.

## 7. Methods

The harmonic, angle-resolved magnon measurement and the heating calibration are sound. The weaknesses are a control not matched in Tc and Ic (and one device of each type), a normalization without published data or uncertainty, a gap model not tied to the film's depairing current, and no public data.

## 8. What would settle the open questions

1. Publish B at each temperature with its device, current and uncertainty. (smallest set, with 2)
2. Estimate the depairing current of this film from resistivity and Tc or Hc2, and redo Fig. 4b with a Usadel density of states and the correct Δ(T). (smallest set)
3. Measure the Nb spin-Hall voltage against supercurrent.
4. Match the control in Tc and Ic, or compare at equal Is/Ic.
5. Several devices, and field dependence, to test flux-related alternatives.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: signal falls with supercurrent at 2–3 K | established |
| C-05: supercurrent-controlled magnon transport | established |
| C-06: modulation without Joule heating | established |
| D-08: gap suppression quantitatively explains it | not established |
| E-01: suppression originates from gap reduction | not established |
| E-02: direct evidence of magnon–quasiparticle control | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc 2 K lower in YIG/Nb | 1 | Supported | none | High |
| A-02 | Exchange field may lower Tc | 1 | Supported | none | Medium |
| A-03 | Damping higher at 2 K | 1 | Unsupported | Minor | High |
| A-04 | Coercive field 0.2 mT | 1 | Supported | none | High |
| A-05 | Injector heating values | 1 | Supported | none | Medium |
| A-06 | Oersted field negligible | 1 | Supported | none | High |
| B-01 | 2ω angular dependence | 1 | Supported | none | High |
| B-02 | Only thermal magnons seen | 1 | Supported | none | Medium |
| B-03 | Quasiparticle signal in Nb | 2 | Supported | none | Medium |
| B-04 | Governed by Δ and δμ | 2 | Partially Supported | Minor | Medium |
| C-01 | Signal falls with current, 2–3 K | 2 | Supported | none | High |
| C-02 | Unchanged at 4–5 K | 1 | Partially Supported | Minor | Medium |
| C-03 | AlOx control flat | 1 | Supported | none | High |
| C-04 | Control shows interfacial origin | 2 | Partially Supported | Major | Medium |
| C-05 | Supercurrent control demonstrated | 2 | Supported | none | Medium |
| C-06 | No Joule heating | 1 | Supported | none | High |
| D-01 | B from AlOx device | 2 | Contradicted | Major | High |
| D-02 | Device correction of B | 2 | Unsupported | Major | High |
| D-03 | Eq. (2) gap law | 2 | Contradicted | Critical | High |
| D-04 | Δ0(T) formula | 1 | Contradicted | Major | High |
| D-05 | Eq. (3) with δμ | 2 | Unsupported | Major | Medium |
| D-06 | Weak δμ dependence | 1 | Supported | none | High |
| D-07 | δμ from literature | 1 | Partially Supported | Minor | Medium |
| D-08 | Quantitative explanation | 2 | Unsupported | Critical | High |
| D-09 | Mismatch due to Eq. (2) | 1 | Unsupported | Minor | High |
| D-10 | Why none at 4–5 K | 2 | Contradicted | Minor | Medium |
| E-01 | Cause is gap suppression | 3 | Unsupported | Critical | Medium |
| E-02 | Direct evidence of interaction | 3 | Partially Supported | Major | Medium |
| E-03 | Route to efficient devices | 2 | Partially Supported | Minor | Medium |
| E-04 | Largely unexplored | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Anthore et al. 2003 | full_text | confirmed |
| C-002 | Clem and Kogan 2012 | full_text | confirmed |
| C-003 | Randle et al. 2023 | full_text | confirmed |
| C-004 | Kato et al. 2019 | full_text | confirmed |
| C-005 | Dinner et al. 2011 | full_text | confirmed |
| C-006 | Cornelissen et al. 2016 | full_text | confirmed |
| C-007 | Jeon et al. 2020 | full_text | confirmed |
| C-008 | Bardeen 1962 | metadata | unverified |
| C-009 | Correction notice to ref 39 (not read) | metadata | unverified |
| C-010 | Shan et al. 2016 (ref 35) | metadata | unverified |
| C-011 | Kim et al. 2026 (ref 9, record only) | metadata | unverified |

## Appendix C: Limits of this review

- The published journal version was not read.
- Raw data are not available; values were read from the PDF's vector graphics, and fits use the plotted error bars.
- Refs 29 and 35 were not read; long sources were read selectively.
- Numerical re-evaluation of Eq. (3) is this review's own; no Usadel calculation was done.
- Depairing-current comparison uses a different Nb film and is an order of magnitude only.
