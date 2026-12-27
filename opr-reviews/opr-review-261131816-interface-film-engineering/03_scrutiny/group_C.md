# Group C: Spin-charge interconversion measurements

### C-01: Lock-in measurement

**Check.** Bias, frequency and instrument type are given (p. 6). Lock-in phase/quadrature, time constant, number of sweeps averaged and noise floor are not (P-39), and no excitation-dependence check is shown (P-30). Adequate as a statement of method.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Baseline offset from misalignment does not affect 2ΔRxy

**Check.** 2ΔRxy is a difference between saturated states, so a field-independent offset cancels; this is logic. The offsets are about 0 Ω, 1.08 Ω and 24.3 Ω in Fig. 4a–c, 10^3 times the step in 4c. [35] (C-004, full text) finds that planar Hall effect from misalignment "is manifested as a shift in the measured baseline resistance, but does not alter the spin Hall signal", and [38] (C-001) attributes a 67 Ω offset to the same cause. Field-dependent drift of a large offset could bias the levels (Fig. 4c's positive branch drifts by about 10 mΩ over 0.3 T), which the averaging windows (P-16) do not address; a minor caveat.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Sample 1 gives 3 mΩ, sample 2 gives 13 mΩ

**Check.** Fig. 4a and 4b are labelled 2ΔR = 3.42 mΩ and 12.894 mΩ; the steps read from the plots agree (about 3.4 and 12.5–13 mΩ). They are single devices; how they were chosen is not stated (P-8, P-19). Fig. 4d's highest 100 nm point for sample 2 is about 12 mΩ, not 12.9, and Table 2's mean is 9.8 mΩ, so the 13 mΩ quoted is the largest device rather than a typical one (P-3, P-37). The traces show trace and retrace with switching near ±0.05–0.1 T (P-35).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Sample 3 gives 24 mΩ, nearly twice sample 2

**Check.** Fig. 4c is labelled 24.337 mΩ; the step is visible above a point-to-point scatter of roughly ±8 mΩ. It is the largest of the three sample-3 devices (Fig. 4d: about 15, 20, 24.5 mΩ). 24.3/12.9 = 1.9 for the shown devices; the means give 19.8/9.8 = 2.0. "Processed identically" is not documented (same run or separate runs is not stated, P-37).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Table 2 means and standard deviations

**Check.** From Fig. 4d (300 dpi), sample 3 at 100 nm: about 15, 20, 24.3 mΩ → mean 19.8, s.d. 4.7 (Table: 19.8 ± 4.8). Sample 2: four circles at about 7, 9, 10, 12 mΩ → mean 9.5, s.d. 2.1 (Table: 9.8 ± 2.5); sample 1: points at about 2, 3, 4 mΩ (five devices, overlapping) → consistent with 3.2 ± 0.8. Unit of replication (device) and N are stated (P-17); whether devices come from independent fabrication runs is not (P-37).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Output raised from 3 mΩ to 24 mΩ

**Claim (verbatim).** "we increase the interconversion output signal from 3 mΩ to 24 mΩ" (Abstract)

**Internal evidence.** 3 mΩ is close to the sample-1 mean (3.2 ± 0.8) and to the device shown (3.42); 24 mΩ is the best sample-3 device (24.3), while the sample-3 mean is 19.8 ± 4.8 (Table 2). The abstract thus compares a typical device with the best one: ratio 8 as written, 6.2 for means (19.8/3.2), 7.1 for the two devices shown (24.3/3.42). The increase itself is clear: Welch t for sample 1 vs 2 is 6.6/1.30 = 5.1, and for 2 vs 3 is 10.0/3.04 = 3.3 (about 2.8 degrees of freedom, p ≈ 0.05), with N = 5, 4, 3.

**Literature.** None needed.

**Alternatives.** Batch-to-batch variation would affect the size of the step between conditions if each condition is one fabrication run (P-37, not stated). The AHE estimate (C-09) is about 2.3 mΩ at 100 nm, comparable to sample 1's signal; subtracting it would increase the ratio, not decrease it.

**Standard practice.** P-3 and P-37: quote typical (mean ± s.d.) values in the abstract, or state "up to".

**Strongest reading.** The mean output at 100 nm rises from 3.2 ± 0.8 mΩ (no Ti, GeTe1) to 19.8 ± 4.8 mΩ (Ti, GeTe2), with a best device of 24 mΩ.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; Fig. 4a, 4c, 4d
- **Would settle it:** Stating mean values (or "up to 24 mΩ") and the number of fabrication runs per condition.

### C-07: Systematic increase from sample 1 to 3; larger at 100 nm than 250 nm

**Check.** At 100 nm the ranges do not overlap (sample 1 ≤ 4 mΩ, sample 2 about 7–12, sample 3 about 15–24.5; Fig. 4d). At 250 nm, sample 2 (about 4–7.5 mΩ) and sample 3 (about 12–13 mΩ) are below their 100 nm values. Sample 1 has no 250 nm points although the Fig. 4d caption lists both sizes for all three conditions (P-5; cosmetic). [38] (C-001) shows 2ΔR ∝ 1/wPt for CoFe/Pt (Supplementary Note 8 there), so the direction of the size effect is as expected. The number of 250 nm devices is not given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: Onsager reciprocity "confirms" a genuine interconversion signal

**Claim (verbatim).** "This is what we measure, 2ΔR = +7.6 mΩ and −8.9 mΩ, which confirms that the signal is a genuine interconversion signal." (S2)

**Internal evidence.** Fig. S2 shows direct and inverse configurations on one 250 nm device of a different stack, TiN/GeTe/Ti(2)/CoFe(10)/Ti(20), with magnitudes differing by 15% (7.6 vs 8.9) and no uncertainty.

**Literature.** Reciprocity on exchanging current and voltage leads with reversed magnetization is the Onsager–Casimir relation obeyed by any linear-response transverse resistance; it is a consistency check, which is how [38] (C-001) uses it ("The magnetic hysteresis loops of RISHE and RSHE are reciprocal, following the Onsager relations"). [35] (C-004) shows that the AHE generated in the ferromagnet "appears with the same symmetry as the ISHE" and "adds to the spin Hall signal" in this geometry, so symmetry and reciprocity do not separate the two.

**Alternatives.** AHE from vertical current paths in CoFe; ordinary Hall effect from the CoFe stray field (raised in [31], C-002); conversion in Ti or residual Sb2Te3 rather than GeTe. All are reciprocal.

**Standard practice.** P-9, P-11, P-31: separating spurious Hall effects needs geometry/thickness dependences and modelling ([35]), or a control device without the spin-orbit layer (P-32).

**Strongest reading.** The S2 device's signal is reciprocal within about 15%, consistent with linear response; it does not establish that the signal is spin-charge interconversion.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S2, Fig. S2; C-004; C-001
- **Would settle it:** A control device identical but without GeTe (CoFe/Ti/TiN), or a GeTe thickness series, measured in the same configuration.

### C-09: AHE is "only a small part" of the signal

**Claim (verbatim).** "The simulations show that the AHE accounts for only a small part of the signal measured in the main text." (S4)

**Internal evidence.** Fig. S7b gives 2ΔR_AHE ≈ 2.5 mΩ at 90 nm and 2.0 mΩ at 120 nm, so about 2.3 mΩ at 100 nm. Against the Table 2 means that is 2.3/3.2 = 73% for sample 1, 2.3/9.8 = 24% for sample 2 and 2.3/19.8 = 12% for sample 3. The FM thickness assumed in Fig. S7b is not stated; Fig. S7c (ΔR_AHE vs t_fm, size not stated) gives about 0.3 mΩ for t_fm = 20 nm and t_GeTe = 10 nm, a factor of about 4 lower than S7b after doubling. The FEM inputs (CoFe AHE angle, resistivities, interface resistance) are not given (P-2). The ordinary Hall effect of stray fields and the sidewall current paths of Fig. S8 are not simulated.

**Literature.** [35] (C-004) found the AHE "accounts for less than 10%" of the CoFe/Pt signal in its devices, using FEM tied to measured parameters; the method is standard.

**Alternatives.** If the S7c value applies, the AHE share is smaller; if S7b applies, sample 1's signal is mostly AHE.

**Standard practice.** P-31: simulations using measured device resistivities and the actual FM thickness, ideally checked by a thickness series.

**Strongest reading.** The simulated AHE is small (≲ 25%) compared with the Ti-interlayer devices' signals; for sample 1 it is comparable to the signal.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7b, S7c; Table 2
- **Would settle it:** The FEM parameters and the AHE estimate for the exact geometry of each sample, compared with the measured signals.

### C-10: Room-temperature spin-charge interconversion in FESO nanodevices of sputtered GeTe

**Claim (verbatim).** "Here we demonstrate room-temperature spin-charge interconversion in patterned FESO nanoscale devices based on sputtered GeTe" (Abstract)

**Internal evidence.** Fig. 4 shows, at room temperature, a transverse resistance step that reverses with the CoFe magnetization in every device condition, with trace/retrace hysteresis matching CoFe switching, signals that rise with the Ti layer and the GeTe2 recipe and fall from 100 to 250 nm. These features fit spin-charge interconversion. What the paper offers to exclude other origins is the reciprocity check (C-08, which cannot exclude them) and an AHE simulation (C-09, small for samples 2–3, comparable for sample 1). There is no device without GeTe, no GeTe-thickness or temperature dependence, and no estimate of the share of current or spin current reaching GeTe. S1 implies TiN dominates the stack conductance (stack 27.7 Ω/□ vs about 239 Ω/□ for 10 nm of GeTe1 at its Table 1 resistivity), and Fig. S8 shows CoFe contacting GeTe and TiN directly at the sidewall. A residual Sb2Te3 layer (B-08), itself a spin-charge converter ([31], C-002), and the Ti layer (orbital Hall response, [47], C-009) also sit in the injection path.

On "FESO": the devices are spin-orbit readout devices made from a ferroelectric material; ferroelectric control was not achieved (C-11), so FESO operation is not demonstrated, which the conclusions acknowledge.

**Literature.** [38] (C-001) and [35] (C-004) establish the T-shaped local geometry as a valid readout of spin-charge conversion when spurious effects are quantified; [24] (C-007) shows ferroelectrically controllable SCC in epitaxial GeTe, making GeTe a plausible source.

**Alternatives.** As listed: AHE (partly addressed), stray-field ordinary Hall (not addressed), conversion in Ti, TiN or residual Sb2Te3 (not addressed). The size dependence does not discriminate, since the simulated AHE also falls with size (Fig. S7b).

**Standard practice.** P-7, P-27, P-32: a control without the spin-orbit layer, or a thickness series of that layer, is what normally ties the signal to it; the abstract also needs to distinguish "FESO device" from "spin-orbit readout device with a ferroelectric".

**Strongest reading.** Room-temperature, magnetization-reversible transverse signals of 3–24 mΩ are measured in 100–250 nm CoFe/(Ti)/GeTe/TiN spin-orbit readout devices, and are consistent with spin-charge interconversion; that GeTe is the converting layer is plausible but not isolated, and FESO functionality is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; S1; S2; Fig. S7; Fig. S8; p. 8; C-004
- **Would settle it:** The same device without GeTe (CoFe/Ti/TiN and CoFe/Ti/Sb2Te3-residue controls), or a GeTe thickness series.

### C-11: Ferroelectric switching was not achieved

**Check.** Reported as a negative result in the text and S5; no poling voltages, pulse parameters or data are shown. A failed attempt reported by the authors needs no further evidence for the statement itself.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-12: Failure due to current shunting

**Claim (verbatim).** "…owing to current shunting (see supplementary material S5)." (p. 8)

**Internal evidence.** S5 gives an argument and a schematic (Fig. S8): native sidewall oxide is an imperfect barrier, so part of the poling pulse bypasses the GeTe; the CoFe wire limits the applicable current. No measurement (sidewall resistance, leakage, applied voltages, breakdown) supports it.

**Literature.** None cited.

**Alternatives.** The 10 nm GeTe at 3.5×10^20 cm−3 holes may screen the field; the TiN/GeTe stack may not allow poling irrespective of the sidewall.

**Standard practice.** Report the voltages applied and the current paths measured.

**Strongest reading.** Shunting is a plausible hypothesis, not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S5, Fig. S8
- **Would settle it:** Poling data (voltage, current, pulse width) and a measured sidewall/leakage resistance.

## Group C summary

- Verdicts: 7 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07, C-10
- Registry changes made in this phase: none
