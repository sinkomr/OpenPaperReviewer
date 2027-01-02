# Phase 3: Group F, Superconducting-state relaxation

### F-01: Relaxation drop at 0.31 T

**Claim (verbatim).** "when we reduced the frequency to 4.34 MHz corresponding to 0.31 T, a signature of the onset of superconductivity was observed" (Sec. 4.4.2, p.16; Fig. 13)

**Internal evidence.** At 0.314 T 1/T1T falls from 1.47 to 1.23 (s K)^-1 at 1.38 K, well outside the scatter of the other runs (sd 0.02-0.04). The paper's Hc2 data put the onset at 0.464 T near 2.35 K (0.485 T at 2.34 K) and Hc2(1.4 K) near 0.85-0.9 T, so at 1.4 K the 0.46 T runs are at about half Hc2. Both 0.46 T runs are flat to 1.4 K. The text reports this without reconciling it.

**Alternatives.** Filling of the vortex-state DOS with field (weakens but should not erase the drop at H/Hc2 = 0.5); surface or minority superconductivity sensed by the shift criterion; rf penetration or recovery distortions in the mixed state; a difference between runs. No recovery curves or spectra below Tc are shown.

**Standard practice.** Field series, recovery curves and in-situ detection of Tc during the T1 runs (P-16, P-17).

**Strongest reading.** 1/T1T decreases below about 2.6 K in one run at 0.31 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4(c), 13
- **Would settle it:** Repeat at 0.31 and 0.46 T with recovery curves and simultaneous tank-frequency Tc.
- **Summary:** A drop below about 2.6 K is real, but nothing happens at 0.46 T where superconductivity is also expected.

### F-02: No drop at 0.46 T

**Claim (verbatim).** "no evidence for the onset of superconductivity was observed" (Sec. 4.4.2, p.16; Fig. 13 (6.29 MHz))

**Check.** Means 1.49 (ZFC) and 1.51 (FC). The consequence for F-01 is treated there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 13
- **Summary:** Both 0.46 T runs are flat from 10 to 1.4 K.

### F-03: No coherence peak seen

**Claim (verbatim).** "the absence of a coherence peak in 1/T1T around Tc" (Abstract; Sec. 4.4.2; Fig. 13)

**Internal evidence.** Points at 3.0, 2.8, 2.6 K are at or just below the 1.49 line; none lies above it. This is a statement about 11 points at one field. It does not by itself bear on pairing (F-07).

**Literature.** Coherence peaks are often suppressed by magnetic field [C-011].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 13
- **Summary:** No rise above the normal-state value appears on cooling at 0.31 T.

### F-04: Where the coherence peak is

**Claim (verbatim).** "There is no increase in 1/T1T just above Tc (the so called coherence peak)" (Sec. 4.4.2, p.17)

**Internal evidence.** The abstract says "around Tc".

**Literature.** The peak is an increase of 1/T1 just below Tc [C-011].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011; paper: Sec. 4.4.2
- **Would settle it:** Correct the sentence.
- **Summary:** The Hebel-Slichter peak lies just below Tc, not above it.

### F-05: Two-step decrease

**Claim (verbatim).** "accompanied by a two-step decrease just below Tc" (Abstract; Sec. 4.4.2; Fig. 13)

**Internal evidence.** Red points (read from the figure): 1.47 (2.6 K), 1.42 (2.4), 1.38 (2.2), 1.42 (2.0), 1.43 (1.8), 1.38 (1.6), lower below. The step-like shape comes from the 2.2 K point, about 0.045 below its neighbours. The blue and green runs, where nothing is expected, have sd 0.035 and 0.022, so this is a 1.3-2 sigma point in one run with no error bars. The dashed line through it is a guide.

**Alternatives.** Ordinary scatter, with a single smooth decrease below about 2.6 K.

**Standard practice.** Error bars, denser points and a repeat run (P-12).

**Strongest reading.** 1/T1T falls below about 2.6 K, most steeply below 1.8 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 13
- **Would settle it:** A repeat with error bars and points every 0.1 K from 1.4 to 2.8 K.
- **Summary:** The second step rests on one point 0.05 below its neighbours, comparable to the scatter.

### F-06: Multi-gap state

**Claim (verbatim).** "In the superconducting state, a multi-gap superconducting behavior was observed at 2.17 GPa and 3 K" (Sec. 5, p.18)

**Internal evidence.** No one-gap or two-gap model is fitted, data stop at T/Tc about 0.37-0.5, and the 3.0 K point is at the normal-state value. Sec. 4.4.2 says the data give no conclusive result; the conclusions state an observation.

**Literature.** Multigap behaviour was reported by muSR in the Td phase [C-003] and by point contact in 1T′ [C-009, abstract]. That makes it plausible, but is not an observation by this work.

**Alternatives.** Single-gap behaviour in a mixed state with a field-induced residual DOS.

**Strongest reading.** The data do not discriminate gap structures.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-05
- **Basis:** paper: Fig. 13; Sec. 4.4.2
- **Would settle it:** 1/T1 to well below Tc/3 at low field, with model fits.
- **Summary:** It rests on the unresolved two-step shape; no gap fit is made, and at 3 K there is no drop.

### F-07: Unconventional superconductivity

**Claim (verbatim).** "which may be a signature of unconventional superconductivity" (Abstract)

**Internal evidence.** The two-step shape is not established (F-05). A missing coherence peak at 0.31 T (H/Hc2(0) of roughly 0.2-0.3) is expected from field suppression in many conventional superconductors.

**Literature.** A review states that absence of the peak is not necessarily an indication of unconventional superconductivity [C-011]. Transport work on disorder argues for s++ [C-001].

**Alternatives.** Conventional s-wave with field or damping suppression of the peak.

**Standard practice.** Low-temperature power law or exponential, and field dependence.

**Strongest reading.** No coherence peak was seen at 0.31 T; the pairing symmetry is not constrained.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-05
- **Basis:** paper: Fig. 13; C-011
- **Would settle it:** Zero-field or low-field T1 (NQR) through Tc to low temperature.
- **Summary:** Neither feature distinguishes unconventional pairing at this field and data quality.

### F-08: 1T′ phase at 2.17 GPa

**Claim (verbatim).** "the topologically trivial 1T′-phase of MoTe2" (Sec. 4.4.2, p.17; Sec. 5)

**Literature.** Piva et al. find 1T′ at high pressure [C-001]; Zhang et al. call it topologically trivial [C-009]. That the present powder is single phase at 2.17 GPa is not checked here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-009
- **Summary:** Published work describes the high-pressure 1T′ phase as centrosymmetric and topologically trivial.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none across groups
- Registry changes made in this phase: none
