# Group C: Precision Hall resistance against temperature

### C-01: (15 ± 23)×10^-9 at 50 K

**Claim (verbatim).** "we obtain relative deviation of the Hall resistance from RK/2 of (15 ± 23) nΩ Ω−1 … at 50 K, with an external magnetic field of 12 T and a dc current of 10 µA." (abstract)

**Internal evidence.** Fig. 3a and 3d show the value. The Fig. 2c panel ratio 12.906403922 gives, with RK/2 = 12906.403730 Ω and RS = 1000 Ω, +14.9×10^-9, which reproduces it. The error bar should be the combined 34×10^-9 (C-02). Against this one agreement: in the same series (Fig. 3d, 12 T, 10 µA, N = 50) the deviations are +1.42 (1.5 K), +0.64 (10 K), -0.06 (20 K), -0.45 (30 K), -0.18 (40 K), +0.02 (50 K), -0.35 (60 K), -1.98 (100 K) ×10^-6, each ±0.03×10^-6 read from the plot, with bars of about 0.02-0.07×10^-6. Six of eight temperatures are about 5 to 30 error-bar half-widths from zero, with alternating sign. Something that is not in the budget moves RH by 10^-7 to 10^-6 between settings.

**Literature.** QHR metrology accepts a plateau value only after Rxx, contact, current-dependence, position-on-plateau and contact-pair tests [C-002] [C-003].

**Alternatives.** (a) Chance or selection: with settings scattering by ~5×10^-7, one of eight landing within 3×10^-8 of zero is unsurprising, and a second (20 K, -61×10^-9) is near it. (b) Gate-voltage choice per temperature (the authors suggest this, p. 4), which would mean the value depends on an operating point chosen by an unstated rule. (c) True quantization at 50 K with faulty settings elsewhere. Nothing shown separates (c) from (a) or (b): no repeat at 50 K, no current or gate dependence, no Rxx, no second contact pair or device.

**Standard practice.** P-4, P-6, P-11, P-13: none is reported.

**Strongest reading.** One DCC run on one device at 50 K returned a mean within 15×10^-9 of RK/2, consistent with it at the listed 34×10^-9.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Fig. 2c, p. 4; C-002
- **Would settle it:** repeated 50 K runs after thermal cycling, at several currents, gate points and contact pairs with Rxx recorded, chosen by a rule fixed beforehand.
- **Summary:** the number was measured, but it is one setting in a series that scatters by up to microhms per ohm, so reproducible quantization at this level is not shown

### C-02: 23 ppb relative uncertainty

**Claim (verbatim).** "(23 parts per billion of relative uncertainty) at 50 K" (abstract; p. 2)

**Internal evidence.** p. 3 gives the combined standard uncertainty as about 3.4×10^-8, with 2.3×10^-8 as only the repeatability term. The abstract therefore quotes one component as the whole. See B-03 for what that component is.

**Literature.** None needed: this is the paper's own definition of its combined uncertainty.

**Strongest reading.** 23 ppb is the measurement's own scatter term; the weaker statement that holds, on the paper's own budget, is a relative uncertainty of 34 ppb. As written, "relative uncertainty" of 23 ppb conflicts with p. 3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract p. 1 against p. 3
- **Would settle it:** quote (15 ± 34)×10^-9, or show why bridge, standard and leakage terms do not apply.
- **Summary:** 23 ppb is one term; the paper's own budget gives 34 ppb

### C-03: at 100 K, "2 ppm of relative uncertainty"

**Claim (verbatim).** "At 100 K, the system exhibits QHR with 2 parts per million of relative uncertainty." (abstract)

**Internal evidence.** Fig. 3d at 100 K: deviation ≈ -1.98×10^-6 with a bar of about ±0.07×10^-6 (read from the panel). The figure's label and p. 4 call 2 µΩ/Ω a "relative deviation"; the abstract and p. 2 call it an uncertainty. The plotted value is about 28 bar widths from RK/2, so the device there is measurably not at the quantized value.

**Alternatives.** Dissipation at 100 K (thermally activated Rxx) would give such an offset; Rxx at 100 K is not reported.

**Strongest reading.** At 100 K the Hall resistance was within about 2 ppm of RK/2 (2 ppm below it). That weaker statement holds; the reading of 2 ppm as an uncertainty of a quantized value does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d, p. 4
- **Would settle it:** Rxx and s at 100 K, or restating the number as a deviation with its uncertainty.
- **Summary:** 2 ppm is the offset from RK/2, not the uncertainty

### C-04: (-61 ± 16)×10^-9 at 20 K

**Claim (verbatim).** "the relative deviations are (−61 ± 16) × 10−9 Ω Ω−1 at T = 20 K" (p. 4)

**Internal evidence.** Fig. 3a and 3d agree. With the other terms of the budget added to 16×10^-9 (√(16² + 10² + 20² + 10²) = 29×10^-9) the value is 2.1 standard uncertainties from zero. It is called a "10−8level" result; it is 6×10^-8.

**Strongest reading.** A measured value near -6×10^-8 at 20 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,d
- **Summary:** reported value matches the figure; its offset from RK/2 is taken up under C-01

### C-05: why 1.5 K departs

**Claim (verbatim).** "Especially, at T = 1.5 K, the relative deviation increases by an order of magnitude. We suggest that this behavior may arise from uncertainties in the selection of the optimal gate voltages, together with temperature-induced carrier density shift and charge redistribution at the CrOCl interface." (p. 4)

**Severity.** The paper words this as a suggestion ("We suggest that this behavior may arise from", p. 4) and rests no conclusion on it. What the departures do to the headline values is counted under C-01, so for this sentence a caveat is enough.

**Internal evidence.** 1.42×10^-6 against 6×10^-8 at 20 K is a factor of 20 or more, so "an order of magnitude" holds or is conservative. The explanation is offered as a suggestion and not tested. A larger departure at 1.5 K than at 20 K runs against the usual improvement of quantization on cooling, and 10, 30, 40 and 60 K also depart, which the sentence does not address.

**Alternatives.** Contact or contact-pair problems, parallel conduction, residual Rxx, drift between cooldowns, bridge or wiring offsets.

**Standard practice.** P-5, P-7, P-13.

**Strongest reading.** The 1.5 K value departs strongly; its cause is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d, p. 4
- **Would settle it:** RH and Rxx against gate voltage at each temperature.
- **Summary:** untested explanation of a departure that bears on whether the plateau is quantized

### C-06: "only known system" at 10^-8 near liquid temperature

**Claim (verbatim).** "Clearly, the current graphene/CrOCl system is the only known system that enters the 10−8level near the liquid temperature." (p. 4)

**Internal evidence.** The phrase presumably means liquid-nitrogen temperature (77 K). The highest temperature at the 10^-8 level in Fig. 3d is 50 K; at 60 K the deviation is 3.5×10^-7 and at 100 K 2×10^-6. There is no point at 77 K.

**Strongest reading.** A single reading at 50 K is at the 10^-8 level.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** a measurement at 77 K with full quantization tests.
- **Summary:** no 10^-8 data near 77 K

### C-07: measurements at different temperatures and magnetic fields

**Check.** The conclusion says the DCC was used at different temperatures and magnetic fields; all DCC data shown are at 12 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a,d, p. 5
- **Would settle it:** show the other-field DCC data or remove the words.
- **Summary:** no precision data at any field but 12 T

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
