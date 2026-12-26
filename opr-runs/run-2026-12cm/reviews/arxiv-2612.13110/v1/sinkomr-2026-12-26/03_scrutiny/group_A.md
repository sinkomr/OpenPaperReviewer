# 03 Scrutiny, group A: Devices, measurement integrity and priority

### A-01: Priority of the comparison

**Claim (verbatim).** "We present for the first time a direct comparison between the Hall Effect and Split C-V by performing Split C-V directly on Hall bars." (Abstract, p. 1)

**Internal evidence.** The paper offers no search or argument for priority beyond the remark that few comparisons on the same device exist (p. 2).

**Literature.** Chen et al. [C-001] measured split C-V and Hall effect on n-channel Si MOSFETs, the 500 x 160 um ones being Hall bars, from 300 K to 4 K: 'The n-MOSFETs with a gate length/width of 500 um/160 um are of the Hall bar structure'. The authors' own earlier work [24] already compared Hall effect and split C-V on CMOS devices [C-007, abstract]; the paper says those were different device types.

**Alternatives.** The sentence could be meant for industrial FD-SOI only. It is not written that way; the conclusion (p. 8) is, and that narrower form is A-02.

**Standard practice.** A priority claim needs the closest prior work cited and distinguished (P-5). Not treated as headline: no result or conclusion of the paper depends on being first. The restricted form is stated in the paper itself (p. 2, Introduction: 'on 28 nm FD-SOI Hall bars'; Sec. VI, p. 8), so correcting the abstract sentence leaves every conclusion standing: Minor.

**Strongest reading.** A comparison with split C-V taken on the Hall bars of a commercial 28 nm FD-SOI process, with co-integrated MOSFETs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-007
- **Would settle it:** Restrict the sentence to 28 nm FD-SOI and cite Chen et al.
- **Summary:** Split C-V on Hall-bar Si MOSFETs compared with Hall effect down to 4 K was published in 2025.

### A-02: First Hall-bar split C-V on 28 nm FD-SOI

**Claim (verbatim).** "In this work we have demonstrated, for the first time, the extraction of Split C-V mobility on 28 nm FD-SOI Hall bars, enabling a more direct comparison between the Split C-V and Hall Effect methods than has previously been possible." (Sec. VI, p. 8)

**Internal evidence.** Figs. 5c, 6c, 7c and 9 show split C-V on the Hall bar. Priority for this specific process rests on two web searches that found no earlier case; that is weak evidence, hence Low confidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 5c
- **Summary:** Hall-bar split C-V is shown; no earlier 28 nm FD-SOI case was found in a short search.

### A-03: Contact equivalence from 4T spread

**Claim (verbatim).** "The matched response of all contact pairs confirms similar contact resistances for all 6 probes and that the design distances were respected upon fabrication." (Sec. II, pp. 2-3, Fig. 1b)

**Internal evidence.** Fig. 1b shows 4T conductivity of six pairs agreeing to a few percent. In a four-terminal measurement the voltage probes carry no current, so their contact resistance drops out to first order.

**Alternatives.** Equal 4T values show uniform sheet conductance and probe spacing even if contact resistances differ widely.

**Standard practice.** A contact-resistance statement needs two-terminal or three-terminal data per contact (P-9).

**Strongest reading.** The pairs give the same sheet conductivity, so channel and probe geometry are uniform.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** Two-terminal resistance between each probe pair, at the measurement temperature.
- **Summary:** A four-terminal measurement is insensitive to probe contact resistance, so it cannot show the contacts are alike.

### A-04: Contact resistance negligible

**Claim (verbatim).** "Fig. 1 (c) shows that the 2-terminal (2T) and 4-terminal (4T) conductivities are identical under equivalent bias conditions, confirming that the contact resistance is negligible and can be safely ignored in the Split C-V extraction." (Sec. II, p. 3, Fig. 1c)

**Internal evidence.** Fig. 1c is marked 300 K and the curves overlap. Channel resistance falls about threefold on cooling (p. 5), so a fixed contact resistance weighs about three times more; no cryogenic 2T/4T pair is shown.

**Alternatives.** Contact resistance can change on cooling.

**Standard practice.** The check belongs at the temperatures where the data are used (P-9).

**Strongest reading.** Negligible at 300 K for this Hall bar.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** The same 2T/4T overlay at 20 K and 4 K.
- **Summary:** Shown at 300 K only, while the extraction is used down to 20 K where channel mobility is three times higher.

### A-05: No RC effect at 100 kHz

**Claim (verbatim).** "the gate-to-channel capacitance (CGC ) shown in Fig. 1 (d) is independent of measurement frequency over the range 50 - 500 kHz, demonstrating that the channel resistance does not introduce any significant RC delay" (Sec. II, p. 3, Fig. 1d)

**Internal evidence.** Fig. 1d (marked 300 K) shows overlapping curves to within line width, plateau 0.50 pF. The low-density conclusions are drawn at 20 to 50 K.

**Literature.** Chen et al. [C-001] found split C-V capacitance falling with frequency, more strongly at low temperature. Their 500 um gate at 1 kHz has L^2 f = 2.5e5 um^2 kHz; 9 um at 100 kHz gives 8.1e3, about 31 times less, so a large effect is not expected in strong inversion. Near threshold the channel resistance rises and this scaling does not settle it.

**Alternatives.** Frequency dispersion near threshold at low T would lower N_inv and raise mu_eff at low N.

**Standard practice.** Frequency series at the temperatures of use (P-8).

**Strongest reading.** No RC effect at 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-001
- **Would settle it:** C_GC at 10 kHz to 1 MHz at 20 K, plotted near threshold.
- **Summary:** Frequency independence is shown at 300 K only; dispersion can grow at low temperature.

### A-06: Capacitance matches EOT

**Check.** Recomputed: C_ox = 3.9 x 8.854e-14 F/cm / 1.55e-7 cm = 2.23e-6 F/cm2; area 2.7e-4 x 8.37e-4 cm = 2.26e-7 cm2; C = 0.503 pF, matching the plateau in Fig. 1d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 0.50 pF follows from EOT 1.55 nm and 2.7 x 8.37 um.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
