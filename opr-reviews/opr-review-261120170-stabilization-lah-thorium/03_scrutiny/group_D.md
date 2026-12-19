# Group D: Contactless radio-frequency measurements

Re-read for this group: §2.4, Fig. 4 (viewed), Figs. S26–S28 (S26, S27 viewed), SI §6.

### D-01: Lenz lenses increase the filling factor

**Check.** The cited works show that Lenz lenses focus RF flux onto small samples, including in DACs, and raise sensitivity [C-014, C-015]. The paper uses this as established method, which it is; it does not quantify the gain in its own cells, which is not needed for this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: The ~203 K RF signal belongs to (La,Th)H9-10

**Claim (verbatim).** "The first RF signal at ≈203 K begins to appear already at 214 K (Figure 4g, Supporting Figure S18), corresponds to resistive measurement data (Figure 5a), and should be attributed to (La,Th)H9-10." (p. 8)

**Internal evidence.** Fig. 4d (50 MHz) shows a small step at 203 K; Fig. 4g (2nd harmonic, 400 G) a feature between 195 and 214 K; Fig. S28 a drop in transmitted broadband noise between 193 and 213 K; Fig. S26a a step at 197–202 K. These are on DAC SM (113–123 GPa gradient). The resistive data "corresponding" to it come from other cells (S1, S2 at 123 GPa: onsets ~210–216 K, zero near 178–185 K). The text cites "Supporting Figure S18", which is an XRD figure; the intended reference is unclear (P-18). No RF run without the sample, or above the hydride's synthesis, is shown as a reference (P-56).

**Literature.** Inductive detection of superconductivity in DACs is established [C-013, not verified in this run].

**Alternatives.** RF anomalies can come from changes in the Lenz lens, coil or gasket circuit with temperature; that the same temperature appears in four RF channels (carrier, 2nd harmonic, broadband noise, field series) argues against a single-channel artefact but not against a circuit effect.

**Standard practice.** RF Tc normally compared with resistive Tc on the same sample and pressure (P-57) and shown with a background run (P-56).

**Strongest reading.** DAC SM shows a reproducible RF anomaly at ~197–214 K at 113–123 GPa, in the range of the resistive transitions of other La–Th–H cells at similar pressure, consistent with superconductivity of (La,Th)H9-10.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,g, Fig. S26a, Fig. S28, Fig. 3a
- **Would settle it:** RF and four-probe resistance measured on the same cell at the same pressure.

### D-03: RF transition shifts to lower temperature in 0–4 T

**Claim (verbatim).** "by cooling the sample in a strong constant magnetic field from 0 to 4 T at frequencies of 10 and 75 MHz, we found a shift of the RF transition to the region of lower temperatures (Supporting Figure S26)." (p. 9)

**Internal evidence.** Fig. S26a: 0 T at 75 MHz gives 202 K; 2, 3 and 4 T at 10 MHz give 200, 198.3 and 197.8 K. The 0 T point is at a different carrier frequency, while SI §6 says RF anomaly temperatures vary with frequency across the broad transition. At fixed 10 MHz the shift is 2.2 K over 2 T (~1.1 K/T), monotonic and of the order of the resistive 1.65 K/T (C-06). The curve shapes differ markedly (the 4 T curve has a peak at 201 K absent at 2 T). No 0 T curve at 10 MHz is shown (P-28, P-56).

**Literature.** Not needed.

**Alternatives.** Frequency dependence of the anomaly temperature (for the 0 T comparison); run-to-run thermometry offsets of ~1–2 K (for the 2–4 T series). Neither is excluded by repeated runs.

**Standard practice.** Field series at a fixed frequency including zero field, ideally field-up and field-down repeats (P-28).

**Strongest reading.** At 10 MHz the RF anomaly moves from 200 to 197.8 K between 2 and 4 T, a shift consistent in sign and rough size with superconductivity.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S26a, SI §6
- **Would settle it:** a zero-field curve at 10 MHz in the same run, and repeat cooling at each field.

### D-04: Superconductivity verified by two independent methods

**Claim (verbatim).** "Superconductivity was verified by two independent methods: electrical resistance and contactless radio-frequency measurements under applied magnetic fields at various pressures." (Abstract)

**Internal evidence.** Transport: zero resistance (C-05) and a linear field shift to 16 T (C-06) in DAC S3 at 173 GPa; zero resistance in S1 and S2 at 102–140 GPa. This is the standard evidence for superconductivity in hydrides and is solid. RF: anomalies near 200 K in DAC SM at 123 GPa (D-02) with a field shift of ~2 K between 2 and 4 T at one frequency (D-03). The two methods were applied to different cells at different pressures (S3 at 173 GPa; SM at 113–123 GPa), and neither field series covers the 232 K sample. No magnetic shielding or flux-expulsion measurement is offered (P-25), which the paper discusses (E-08).

**Literature.** Inductive detection is standard in DACs [C-013, unverified].

**Alternatives.** For transport, non-superconducting resistance drops are excluded by zero resistance plus field shift. For RF, see D-02 and D-03.

**Standard practice.** "Independent verification" normally means a second probe on the same sample showing the same Tc and field dependence (P-13, P-27, P-57).

**Strongest reading.** Transport establishes superconductivity in La–Th–H samples near 200–230 K at 100–173 GPa; RF on a separate sample at 123 GPa gives consistent, supporting anomalies near 200 K with a small field shift. They are not two methods applied to the same transition.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. S21, Fig. 4d, Fig. S26a
- **Would settle it:** RF and transport, with field dependence, on one cell at one pressure.

### D-05: A possible (La,Th)H16 gives the RF signal near 253 K

**Claim (verbatim).** "possibly (La,Th)H16, responsible for a strong signal in RF transmission near 253 K" (Conclusions); "should be preliminarily associated with the hexagonal or Fmmm (La,Th)H16 phase" (p. 8)

**Internal evidence.** Fig. 4d (50 MHz) shows a cluster of sharp spikes at ~245–256 K, unlike the step at 203 K; Fig. 4f (2nd harmonic, 200 G, 35 MHz) shows a step in Re U and a peak in Im U near 254 K. No field dependence of this feature is shown; S26 concerns the ~200 K transition. No resistance drop at 253 K appears in any cell; the "weak signal in R(T)" cited (S22b, S25b) is at 238–240 K, at 132–173 GPa, not 123 GPa. The XH16 assignment rests on two alternative indexings (B-05). A Tc of ~253 K at 123 GPa would exceed LaH10 at any pressure (≤250–260 K) and LaH10 at 136–138 GPa (241–243 K) [C-001] (P-12, P-15).

**Literature.** The cited XH18 predictions [C-011] are for MH18 at 350 GPa, far above 123 GPa; they do not bear on XH16 at 123 GPa.

**Alternatives.** Spikes and steps in RF transmission can come from circuit resonances shifting with temperature, ice or condensate on the leads, or gasket/lens effects; none is excluded by a background run or a field shift.

**Standard practice.** A tier-3 Tc above existing records requires field dependence, a second probe and a second sample (P-12, P-13, P-56).

**Strongest reading.** DAC SM shows an RF anomaly near 250–254 K of unknown origin, and contains a hydride with a large unit cell; neither superconductivity at 253 K nor its link to XH16 is shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 4d,f, Fig. S22b, Fig. S25b, Fig. S13; C-001; C-011
- **Would settle it:** the 253 K RF feature shown to shift to lower temperature in a magnetic field at fixed carrier frequency, and reproduced in a second cell.

### D-06: Bp(0) ≈ 0.18–0.25 T

**Claim (verbatim).** "can be used for rough penetration field assessment Bp(0) ≈ Bmax ‧ (Tc/2‧ΔT) ≈ 0.18 ‒ 0.25 Tesla" (p. 9)

**Internal evidence.** Recomputed: 200 G × 254/(2 × 14) ≈ 0.18 T and 400 G × 214/(2 × 17) ≈ 0.25 T, matching. The formula is given without derivation or reference, and assumes a linear Bp(T) and that the 2nd-harmonic width is set by field penetration rather than by the intrinsic transition width, which the paper elsewhere says is comparable (p. 9). The 0.18 T value uses the 254 K feature (D-05).

**Literature.** None cited.

**Alternatives.** The 2nd-harmonic width reflects inhomogeneous Tc, not Bp.

**Standard practice.** A critical-field estimate normally states its model (P-17).

**Strongest reading.** An order-of-magnitude figure of ~0.1–0.3 T from a heuristic formula.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 4f,g
- **Would settle it:** a derivation or reference for the formula, or a measured Bp(T).

### D-07: XH5.75–6.25 phases show Tc ≈ 83 K at 81 GPa

**Claim (verbatim).** "The XH5.75-6.25 phases show Tc ≈ 83 K at 81 GPa." (Conclusions); abstract: "(La,Th)H5.75-6.25 and Tc ≈ 83 K at 70-80 GPa"

**Internal evidence.** Fig. 4e and S27a show, after polynomial background subtraction, a small step at 83 K at 1.55, 2.22, 3.11 and 4.95 MHz (sub-mV on a 0.33 V signal). S27b (raw, 1.55 MHz) shows a broad V-shaped minimum near 80–90 K in Re U, with the 83 K marker at its bottom, and no visible feature in Im U. No transport, no field dependence. The cell contains at least four phases (B-04), and the paper does not say which one is responsible. The measurement is at 81 GPa, after synthesis at 70 GPa; the abstract's "70-80 GPa" does not match (P-16).

**Literature.** (La,Ce)4H23 shows Tc 78 K at 89 GPa [C-008], so ~80 K in an A15 La–Th hydride is plausible.

**Alternatives.** A background-subtraction artefact at the minimum of the raw signal; a non-superconducting transition in any component (cell, lens, gasket); none is excluded.

**Standard practice.** A new Tc normally needs a field shift or a second probe (P-11, P-13, P-28, P-56).

**Strongest reading.** DAC S5 at 81 GPa shows an RF reflection anomaly at 83 K at four frequencies, consistent with, but not shown to be, a superconducting transition of one of the hydrides present.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, Fig. S27a,b
- **Would settle it:** the 83 K anomaly shown to move to lower temperature in a magnetic field, or a resistive transition at 83 K in a cell with electrodes.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06 (E-09), D-07 (F-04)
- Registry changes made in this phase: none
