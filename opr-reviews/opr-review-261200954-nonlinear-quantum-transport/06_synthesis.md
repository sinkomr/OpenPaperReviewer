# Review of "Nonlinear Quantum Transport in a Ge/SiGe Two-Dimensional Hole Gas"

| | |
|---|---|
| Paper | arXiv:2612.00954, version v2 (3 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports second-harmonic (2ω) longitudinal and transverse voltages in top-gated Ge/SiGe hole-gas Hall bars at 1.7 K under perpendicular field. The signals oscillate with Landau filling, have even/odd field parity along [100], show a parity crossover along [110], and are offset by about a quarter period from the Shubnikov–de Haas oscillations. The observations are well documented and stand (B-01, B-02, C-01, E-01). The mechanism claims do not. The skew-scattering identification applies a zero-field scaling law at 1–3 T, where µB ≈ 76–189 and σxx changes with temperature mainly through Landau-level thermal smearing (D-03, D-05). The figure also contradicts the statement that the other scaling coefficients are near zero (D-04). The π/2 phase shift indicates a density- or energy-derivative response, not specifically a spin texture (E-02). The orientation dependence rests on one device per orientation, with a symmetry-breaking term that the paper itself calls device-specific (C-04, C-06). An ordinary gate-capacitive mechanism known from gated 2D electron gases [C-001] reproduces the parities and the derivative-like phase, and it is not tested. The single most important reason is that the scaling analysis cannot identify a mechanism in the Landau-quantized regime where it was applied.

**In plain language.** The authors drive an ac current through a germanium-based two-dimensional sheet of holes in a magnetic field and see a small extra voltage at twice the drive frequency. This voltage oscillates as Landau levels fill and behaves differently for channels cut along two crystal directions. Those measurements look solid. Their explanation of what causes the signal, a particular scattering process plus a built-in spin–orbit asymmetry, is not established, because the analysis used to pick the mechanism does not apply in a strong magnetic field, and a simpler explanation involving the metal gate on top of the device has not been ruled out.

## 2. What the paper establishes

- **The second-order signals themselves (B-01, B-03, B-04, B-07).** Longitudinal and transverse 2ω voltages quadratic in current, frequency independent from 3.77 to 777 Hz, in a single lock-in quadrature (Fig. S8), reproduced by two longitudinal and two transverse probe pairs on one device (Fig. S6). At B = 0 the longitudinal signal is about 100 times smaller and the transverse one is zero.
- **Field parities (B-02, C-01, C-02).** Along [100], R2ω_xxx is predominantly even and R2ω_yxx odd. Along [110], V2ω_xxx is even at low field and becomes odd-dominant once oscillations appear, while V2ω_yxx stays odd.
- **Quarter-period phase offset (E-01).** Near 1.6–2.1 T, the second-order signals are small at ρxx minima and maxima and peak on the flanks, as stated with "approximately" and "selected intervals".
- **Linear characterization (A-01, A-02, A-04, A-05).** p = 1.54×10¹¹ cm⁻² and µ = 6.88×10⁵ cm²/Vs, single-carrier transport, and a mobility exponent α ≈ 1.52 consistent with remote charged-impurity scattering at 2kF d ≈ 7 [C-003]. τt, kF and d recompute exactly.
- **Symmetry analysis (F-02, F-04, E-03).** C2z forbids in-plane second-order responses, so a C2z-breaking term is required, and the second-order response contains an energy derivative of a transport weight. Both are correct properties of the model.
- **Measurement design.** Simultaneous acquisition of ω and 2ω signals, the lock-in phase check, the frequency sweep, and the comparison of probe pairs on opposite edges are well-chosen controls.

## 3. Main problems

### 3.1 Critical

**Scaling analysis does not identify skew scattering or remote disorder (D-03, D-05; also D-04).** Eq. (2) maps powers of σxx to powers of τ using the zero-field Drude relation, which the paper itself writes down (Sec. III.A), and the source of the law derives it at B = 0 with scattering sources combined by Matthiessen's rule [C-002]. The analysis is done at 1.11–2.75 T. There µB ≈ 76–189, so classically σxx ∝ 1/τ. These fields are also in the SdH regime, where σxx between 1.7 and 6.4 K changes mainly by thermal smearing of Landau levels: at 2.25 T the LK factor falls from ≈ 0.92 to ≈ 0.36, while remote-impurity scattering hardly changes. A thermally damped oscillatory second-order signal and σxx then fall together whatever the mechanism. The fitted lines in Fig. 3(e,f) have intercepts as large as their range (e.g. 1.11 T: zero at σxx² ≈ 0.8 mS²), contradicting "bixx and cixx … are nearly zero" (D-04), so Fig. 3(g,h) plots slopes of offset lines rather than a. The step from "remote impurities limit the mobility" (A-04, which holds) to "remote impurities are the skew scatterers" is not argued. **Resolves it:** test the mechanism where τ varies independently of Landau-level smearing (zero or low field, gate-tuned disorder), or compute the full temperature dependence at fixed B with the kinetic model and compare with Fig. 3; report all fitted coefficients with uncertainties.

### 3.2 Major

- **Untested gate-capacitive mechanism (affects D-03, D-09, E-02, F-01, G-01; Methods Topic 2).** In a gated GaAs 2DEG, V ∝ I² responses in the quantum Hall regime were explained by the drive and Hall potentials modulating the density through the gate capacitance, and they were absent without a gate [C-001]. Such a response has My-preserving parities, a ∂ρ/∂n field dependence (hence a quarter-period offset), a finite longitudinal zero-field signal and SdH-like thermal damping. A reviewer order-of-magnitude estimate gives ≈ 4 µV at 100 nA for this device's ≈ 110 nF/cm² top gate. It relies on assumed dielectric constants and an assumed drain-grounded drive, but it is comparable to the measured few µV. The paper cites [C-001] only for field and contact sensitivity. **Resolves it:** compare gate-dielectric thicknesses or an ungated device; vary drive grounding; test R2ω against the measured ∂R/∂n.
- **π/2 phase as proof of spin texture (E-02).** The phase argument holds for any response proportional to an energy or density derivative of the transport weight, so it does not single out a spin texture [C-001]. The theory cited for spin-texture sensitivity uses relative phases and beating, not this offset [C-004].
- **Orientation dependence vs device variation (C-04, C-06, F-03).** One device per orientation is shown, and λ is described as a "directional bias written into the device". The rotation argument of S10 needs the symmetry axis to stay on crystal [100] in the [110] bar. The proposed sources of λ do not pick out that axis: lateral potential gradients follow the device with an isotropic coefficient [C-006], and the cross-hatch runs along ⟨110⟩ (S1.B). S10 shows the crossover is allowed, not that it follows. The linear [110] data cited for the contrast are not shown (C-03).
- **Model agreement (F-01, D-07).** Fig. 4 is not overlaid on data and differs from it in sign structure (no large negative lobes at ±4–5 T). Its parameters are adopted rather than fitted; the [110] geometry and the temperature series are not computed. The "Zeeman-linear" growth of the slope extrapolates to zero near 0.8 T, not at 0, and no a(B) is computed.
- **ν = 8/3 fractional state (B-08).** A small shoulder at ≈ ±2.3 T (ν = 8/3 is at 2.39 T) on the flank of an integer ρxx peak, at 1.7 K, with no ρxx or Rxy feature, no temperature dependence and no repeat. The only source cited concerns GaAs holes at millikelvin [C-005].
- **Significance claim (G-01).** No charge-noise or qubit measurement; the link to remote disorder, spin texture and device electrostatics rests on D-05, E-02, C-04 and F-03.

## 4. Minor and cosmetic points

- A-03: the Dingle fit is not shown and m* = 0.065 m0 is assumed without source.
- B-05: contact I–V curves cover one polarity on linear axes; "probe reversal" 1–5 vs 5–1 is a lead swap; the 2ω current component under voltage drive is not measured.
- B-06: the ΔT = 0.1–1 mK used to bound thermoelectric voltages is not found in the cited source [C-007]. The time-averaged power for a peak amplitude is Iω²R/2, and 1600 × 200/35 = 9143 Ω (not 9136 Ω). The anti-correlation argument stands.
- C-03: no linear magnetotransport is shown for the [110] device.
- D-06: no uncertainties on the slopes; six fields at oscillation extrema only.
- D-09: the zero-field signal's attribution to disorder eliminates only intrinsic terms; Fig. S6(b) shows a ≈ 2 µV zero-field peak absent from Fig. 1(c) (device and current not identified).
- G-02: "route toward second-order spintronic device design" is too vague to test.
- Not stated: number of devices, which device appears in which figure, gate voltage, currents in Figs. 2 and S6, lock-in time constants, sweep direction, drive grounding.
- Notation: main-text α3 and supplementary α3 denote different terms; the supplementary calculation drops α1 and the main-text α3 that Table I lists. Sec. III.B "including the structures" appears to miss a word. No data or code statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [46] Iwakiri et al. [C-001]: supports the use made of it, and supplies the untested alternative mechanism above.
- [62] Du et al. [C-002]: supports in part; zero-field theory applied at finite field.
- [54] Das Sarma & Hwang [C-003]: supports the remote-impurity reading of α ≈ 1.5 (with the Dingle ratio needed to separate remote from weakly screened background impurities).
- [44] Nakazawa et al. [C-004]: supports the sentence it is cited for; does not supply the π/2-to-spin-texture step.
- [58] Huang et al. [C-005]: supports in part; GaAs holes, not Ge/SiGe as the sentence says.
- [65] Miserev & Sushkov [C-006]: supports the existence of a lateral-potential spin-orbit term.
- SM [1] Leturcq et al. [C-007]: does not support the ΔT value attributed to it.
- [34] Kang et al. [C-008]: background, used as benchmark for scaling practice.
- All 22 records checked with the script matched; no notices. Not read in full: [18], [33], [55]–[57], [63], [64], SM [2], [3]; no verdict rests on them.

## 7. Methods

- Topic 1 (lock-in circuit): phase and frequency checks sound; circuit, grounding, current measurement and settings not stated.
- Topic 2 (alternatives): gate-capacitive mechanism untested; thermoelectric exclusion partly sourced.
- Topic 3 (linear characterization): sound and recomputable; Dingle and mass analyses not shown.
- Topic 4 (scaling): applied outside the regime of its derivation; intercepts unreported and large.
- Topic 5 (model): symmetry analysis sound; simulation not compared quantitatively; parameters adopted.
- Topic 6 (replication): one device per orientation; within-device contact consistency good.
- Topic 7 (reporting): no uncertainties, no data or code statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** A mechanism test in which the scattering time varies independently of Landau-level smearing, or a kinetic-model calculation of the full temperature dependence at fixed B compared with Fig. 3; with all fitted a, b, c and their uncertainties reported.
2. A test of the gate-capacitive mechanism: devices with different gate-dielectric thickness or ungated, drive grounding varied, and R2ω compared with the measured ∂R/∂n.
3. Several devices of each orientation from one chip (or one device with channels along both axes), with linear data for each.
4. A direct overlay of model and data with stated fitted parameters, including the [110] geometry.
5. Low-temperature evidence (ρxx minimum, Rxy plateau, activation) for the ν = 8/3 state.
6. Circuit details: current measurement, 2ω drive current, dV/dI at both polarities, current reversal at fixed probes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: longitudinal and transverse second-order oscillations without in-plane field | established |
| B-02: [100] longitudinal even, transverse odd | established |
| C-01: [110] parity crossover | established |
| E-01: approximately π/2 phase shift at low field | established |
| D-03: σxx² scaling identifies skew scattering | not established |
| D-05: remote charged disorder is the dominant finite-field mechanism | not established |
| F-01: single-mirror model accounts for key observations | established in part |
| C-06: tensor rotation explains [110] parity crossover | established in part |
| G-01: symmetry-resolved probe of device electrostatics linked to qubit-limiting disorder | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Heterostructure layers | 1 | Supported | none | Medium |
| A-02 | p and µ | 1 | Supported | none | High |
| A-03 | Dingle ratio 48.1 | 1 | Partially Supported | Minor | Medium |
| A-04 | Remote impurities limit mobility | 1 | Supported | none | Medium |
| A-05 | Single band | 1 | Supported | none | High |
| A-06 | Identical geometry | 1 | Supported | none | Medium |
| B-01 | Second-order oscillations observed | 2 | Supported | none | High |
| B-02 | [100] parities | 2 | Supported | none | Medium |
| B-03 | Quadratic current scaling | 1 | Supported | none | High |
| B-04 | Zero-field behaviour | 1 | Supported | none | High |
| B-05 | Controls vs pickup and contacts | 2 | Partially Supported | Minor | Medium |
| B-06 | Thermoelectric excluded | 2 | Partially Supported | Minor | Medium |
| B-07 | Frequency independence | 1 | Supported | none | High |
| B-08 | ν = 8/3 fractional state | 3 | Unsupported | Major | Medium |
| C-01 | [110] parity crossover | 2 | Supported | none | Medium |
| C-02 | [110] transverse odd | 1 | Supported | none | High |
| C-03 | Linear transport orientation-insensitive | 1 | Unsupported | Minor | Medium |
| C-04 | Governed by in-plane symmetry | 2 | Unsupported | Major | Medium |
| C-05 | RMS ratio 0.35 → 0.06 | 1 | Supported | none | Medium |
| C-06 | Tensor rotation explains crossover | 2 | Partially Supported | Major | Medium |
| D-01 | E2ω ∝ Ex², slopes fall with T | 1 | Supported | none | High |
| D-02 | Linear in σxx² | 1 | Supported | none | High |
| D-03 | Skew scattering primary origin | 2 | Unsupported | Critical | High |
| D-04 | b and c nearly zero | 1 | Contradicted | Major | High |
| D-05 | Remote charged disorder dominant mechanism | 2 | Unsupported | Critical | High |
| D-06 | |slope| linear in B | 1 | Partially Supported | Minor | Medium |
| D-07 | Zeeman explains linear growth | 2 | Unsupported | Major | Medium |
| D-08 | Zero-field signal T independent | 1 | Supported | none | High |
| D-09 | Zero-field signal disorder-mediated | 2 | Unsupported | Minor | Medium |
| E-01 | ≈ π/2 phase shift | 2 | Supported | none | Medium |
| E-02 | π/2 confirms spin texture | 2 | Unsupported | Major | Medium |
| E-03 | Energy-differential response | 1 | Supported | none | Medium |
| F-01 | Model accounts for key observations | 2 | Partially Supported | Major | Medium |
| F-02 | C2z forbids second-order response | 1 | Supported | none | High |
| F-03 | Origin of λ in strain and lateral gradients | 2 | Unsupported | Major | Medium |
| F-04 | Skew, λ and RSOI indispensable | 1 | Supported | none | Medium |
| G-01 | Probe of device electrostatics, qubit link | 2 | Partially Supported | Major | Medium |
| G-02 | Route to second-order spintronics | 1 | Unsupported | Minor | Medium |

Counts: 20 Supported, 7 Partially Supported, 10 Unsupported, 1 Contradicted, 0 Cannot Evaluate (38 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Iwakiri et al., Phys. Rev. Research 5, L032046 (2023) | full_text | confirmed |
| C-002 | Du et al., Nat. Commun. 10, 3047 (2019) | full_text | confirmed |
| C-003 | Das Sarma & Hwang, Phys. Rev. B 88, 035439 (2013) | full_text | confirmed |
| C-004 | Nakazawa et al., arXiv:2601.13510 (2026) | full_text | confirmed |
| C-005 | Huang et al., Phys. Rev. Lett. 123, 206602 (2019) | full_text | confirmed |
| C-006 | Miserev & Sushkov, Phys. Rev. B 95, 085431 (2017) | full_text | confirmed |
| C-007 | Leturcq et al., arXiv:cond-mat/0107457 (2001) | full_text | confirmed |
| C-008 | Kang et al., Nat. Mater. 18, 324 (2019) | full_text | confirmed |

"Confirmed" means the review's own statement about each source was checked against it. C-007 is confirmed as not containing the value the paper attributes to it.

## Appendix C: Limits of this review

- Raw data, analysis code and simulation code were not available; values were read from figures (rendered at 100–300 dpi), with reading errors of roughly 5–10%.
- The gate-capacitance estimate (Topic 2) uses dielectric constants assumed by the reviewer and not verified in this run, and assumes a drain-grounded drive; it is an order-of-magnitude flag, and no verdict of Contradicted or Critical rests on it.
- References [18], [33], [55]–[57], [63], [64] and SM [2], [3] were record-checked only; [33] was reachable only as an abstract page.
- The formal kinetic theory of S6 was read for structure, not re-derived.
- The run was done in one agent, without sub-agents and without a fresh-context verifier (see 07_verification.md).
