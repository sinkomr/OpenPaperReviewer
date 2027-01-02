# Group C: Nernst measurements

### C-01: Nernst field dependence

**Check.** Fig. 3(a) shows a low-field step and a linear high-field slope at all temperatures, consistent with an anomalous plus ordinary Nernst signal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** The field sweeps show the stated shape.

### C-02: Two peaks in anomalous Nernst signal

**Claim (verbatim).** "The SAxy (T) shows a strong temperature dependence with two broad peaks at ∼ 60K and ∼ 160 K." (Sec. II.B, p.3, Fig. 3(b))

**Internal evidence.** Fig. 3(b) gives SAxy = 7.24 (2 K), 5.96 (20 K), 2.85 (40 K), 1.81 (60 K), 3.28 (80 K), rising to 10.64 nV/K at 160 K. There is a maximum near 160 K and a deep minimum at 60 K. |αAxy| (Fig. 3c) does have an extremum at 60–80 K, and θAN a minimum at 60 K.

**Literature.** [19] reports a sharp dip in the Nernst coefficient near 50 K [C-001].

**Alternatives.** The text may mean the extremum of |αxy| or of the Nernst coefficient in [19].

**Standard practice.** P-6.

**Strongest reading.** One maximum near 160 K, a minimum near 60 K and a rise towards 2 K. An anomaly near 60 K remains (αxy in Fig. 3c has its extremum at 60–80 K), so correcting "peak" leaves the conclusion of Sec. III about contributions around 50 K where it was; that attribution is judged separately (C-07, F-02).

**Would settle it.** A corrected description.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Summary:** The plotted signal has a minimum, not a peak, at 60 K.

### C-03: Nernst maximum and comparison

**Claim (verbatim).** "The maximum value of SAxy (T) ∼ 0.012 µV/K at ∼ 160 K, is comparable to CoFeCrGa (0.018 µV/K) [5], SrRuO3 films (0.03 µV/K) [27]" (Sec. II.B, pp.3–4)

**Internal evidence.** The plotted maximum is 10.6 nV/K = 0.0106 µV/K; the text says ∼0.012.

**Literature.** 0.018 µV/K for CoFeCrGa [C-003] and 0.03 for a compressively strained SrRuO3 film [C-011] are confirmed; 0.039 for CoFeVSb appears in [C-002]. The CrRuMnGe value was not checked. The SrRuO3 tensile film reaches 0.13 µV/K.

**Alternatives.** None needed.

**Standard practice.** P-6.

**Strongest reading.** Of order 0.01 µV/K, 1.7–4 times below the quoted comparators.

**Would settle it.** Tabulated values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); C-003; C-011
- **Summary:** The figure gives 0.011 µV/K, several times below some of the comparison values.

### C-04: Conclusion maxima

**Check.** The conclusion gives SAxy ∼1.2 nV/K; Fig. 3(b) peaks at 10.6 nV/K and the Results say ∼0.012 µV/K (12 nV/K). The αAxy value ∼1×10⁻³ A/mK matches Fig. 3(c). Treated as a transcription error, not a headline result, because the figure and Results give the value.

**Would settle it.** A corrected number.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); Sec. II.B
- **Summary:** The conclusion’s Nernst signal is ten times below the figure.

### C-05: Peak Nernst conductivity 0.01

**Check.** Fig. 3(c) gives 8.1×10⁻⁴ A/mK at 2 K, as does the Introduction; the Results say ∼0.01. The largest magnitude in the panel is 9.0×10⁻⁴ (negative, 80 K).

**Would settle it.** A corrected number.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); Sec. I
- **Summary:** The figure shows 8×10⁻⁴ A/mK, twelve times below 0.01.

### C-06: Extraction of anomalous Nernst signal

**Claim (verbatim).** "In Fig. 3(b), we plot SAxy as a function of temperature, obtained by extrapolating of high-field Sxy (H) curve to zero field on the y-axis [26]." (Sec. II.B, p.3)

**Internal evidence.** The extrapolation is standard and Fig. 3(a) and (b) agree. θAN (Fig. 3f) equals SAxy/|Sxx| for plausible Sxx up to 160 K. No sample, geometry, temperature gradient, noise level or offset control is described (P-3, P-14).

**Literature.** The preprint of [19], by overlapping authors on Mn3SnC, plots a Nernst coefficient ν = Sxy/H of order 1–4 µV K⁻¹T⁻¹, which implies Sxy of µV/K size at a few tesla [C-001]. Here Sxy is below 11 nV/K over ±8 T, and positive at 1 T near 60 K where ν(1 T) there is negative. The published version of [19] was not opened.

**Alternatives.** A unit error in one of the two works; different samples; thermomagnetic or longitudinal pick-up. At 2 K the signal (7 nV/K) requires a voltage resolution of nanovolts per kelvin of gradient.

**Standard practice.** State ΔT, geometry and resolution; show that SAxy/T stays finite as T → 0 (P-13).

**Strongest reading.** A field-odd transverse signal with the plotted shape was recorded; its absolute size cannot be checked.

**Would settle it.** Raw voltages, ΔT, dimensions and a reconciliation with [19].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a,b); C-001
- **Summary:** The set-up is undocumented and the nV/K scale conflicts with the authors’ earlier µV/K Nernst data.

### C-07: 60 K feature as drag

**Claim (verbatim).** "The T ∼ 60 K peak is associated with either phonon-drag or magnon-drag, as discussed in previous work" (Sec. II.B, p.3)

**Internal evidence.** No drag model, field dependence or temperature-law fit of the Nernst signal is given. The feature at 60 K in Fig. 3(b) is a minimum (C-02).

**Literature.** [19] argues from the field dependence of Sxx that phonon drag "can be neglected" and calls magnon drag a candidate, with a Fermi-surface restructuring as another explanation [C-001].

**Alternatives.** Competing electron-like and hole-like contributions (two carrier types reported in [19]); a sign change of one term; Fermi-surface change.

**Standard practice.** P-5.

**Strongest reading.** Something changes near 50–60 K; its origin is open.

**Would settle it.** Field-dependent fits and a κ(T) comparison that isolate drag.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); C-001
- **Summary:** There is no 60 K peak, no drag analysis, and the earlier work dismissed phonon drag.

### C-08: Low-T Nernst angle from phonon drag

**Claim (verbatim).** "The sharp increase below ∼50 K can be attributed to the enhanced phonon-drag effect, which becomes increasingly prominent as the temperature decreases within the expected temperature regime." (Sec. II.B, p.5, Fig. 3(f))

**Internal evidence.** θAN = SAxy/Sxx rises from 0.096% (20 K) to 0.72% (2 K). The implied |Sxx| falls from about 6 to 1 µV/K over the same range while SAxy barely changes (6.0 to 7.2 nV/K), so the rise mainly reflects the denominator. Only two points lie below 40 K.

**Literature.** [19] concludes that phonon drag can be neglected [C-001]. Phonon drag is generally expected to vanish as the phonon population does at low T (established textbook behaviour, not checked against a source in this run).

**Alternatives.** Residual offset in the transverse voltage at low T; the vanishing of Sxx.

**Standard practice.** P-13.

**Strongest reading.** The ratio is largest at 2 K.

**Would settle it.** Data between 2 and 20 K showing SAxy(T).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f); C-001
- **Summary:** The ratio rises because Sxx goes to zero; phonon drag weakens on cooling.

### C-09: Nernst angle maximum

**Check.** Fig. 3(f) shows 0.72% at 2 K and a hump near 160 K. The conclusion rounds to 0.8%. The points at 250 and 270 K are plotted at zero although SAxy there is 6.7 and 3.7 nV/K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(f)
- **Summary:** The 0.72% maximum matches the plotted point.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-06, C-09
- Registry changes made in this phase: none
