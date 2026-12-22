# Group C: Magnetic susceptibility

### C-01: Two characteristic temperatures

**Claim (verbatim).** "a sharp cusp at T1 ≈ 11 K and a broader maximum centred around T2 ≈ 40 K" (p. 9, Fig. 2a)

**Internal evidence.** Fig. 2a shows both. The cusp recurs in Fig. 2b and Fig. S2. The broad maximum (about 1.47 memu/mol-V near 45 K, only about 0.02 above the dip near 30 K) is absent from all three optimised samples in Fig. S2 and is not evident in χ' (Fig. 2b).

**Literature.** No outside source is needed.

**Alternatives.** Impurity (VO2(B) in this batch), residual field at 1 mT, or composition. None is excluded.

**Standard practice.** A weak feature should be reproduced on an independent sample (P-9). (P-5, P-9)

**Authors' strongest reply.** χ2 and Γ2 level off below 40 K (Fig. 5) and χ'' peaks near 30-36 K, so the scale is seen by other probes. These are on the same VO2-containing sample and are not a maximum in χm, so the reproducibility objection stands.

**Strongest reading.** A cusp near 11 K is a robust property of MASS samples; the maximum near 40 K is seen in one batch only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b, S2
- **Would settle it:** DC χm of a VO2-free batch with controlled field, measured with the original batch.
- **Summary:** The cusp reproduces; the 40 K maximum does not appear in the impurity-free samples.

### C-02: Cusp shifts with frequency

**Check.** T1 rises 10.88 to 11.33 K from 3 to 990 Hz. ΔT/(T Δln f) = 0.45/(10.88 x 5.80) = 0.0071, inside the 0.001-0.08 range given for spin glasses [C-014]. The 0.4 and 0.05 mT drives at 660 and 990 Hz are a caveat, but 3-330 Hz at 1 mT already shows the shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-014
- **Summary:** Shift size is that of a spin glass.

### C-03: Dynamics at T2 beyond a spin glass

**Claim (verbatim).** "the AC susceptibility reveals pronounced dynamical behaviour around this temperature over the frequency range 150 < fAC < 990 Hz" (p. 10, Fig. 2d)

**Internal evidence.** The χ'' peak grows about in proportion to frequency: 0.09, 0.17, 0.23 memu/mol-V at 330, 660, 990 Hz (ratios 1 : 1.9 : 2.6 against 1 : 2 : 3), then nearly vanishes at 105 Hz (0.01 against 0.03 expected from proportionality) and is not discernible below. At 990 Hz χ' also dips by about 8 % near 30 K. Drive amplitude changes above 330 Hz (0.4 and 0.05 mT), so frequency and amplitude are confounded at the two largest signals. At the same 1 mT drive, however, χ'' rises from 105 to 330 Hz and its peak moves from 28.8 to 32.0 K (Table S4). DC χ is stated to depend strongly on field.

**Literature.** No source shows that these data are instrumental; this is judgement.

**Alternatives.** A temperature-dependent background, or an effect of the impurity phase. A simple phase error is unlikely, since χ'' would then follow χ' and peak near 11 K. A superconducting Nb check of amplitude and phase is mentioned but not its temperature or amplitude range or result.

**Standard practice.** Equal amplitude at all frequencies and an empty-holder or phase-pure control are normal for a new dynamic feature. (P-15, P-19)

**Authors' strongest reply.** Amplitude and phase were checked with Nb (Methods p. 22), and 105 and 330 Hz share one drive amplitude (Table S4, p. 46). This establishes that a frequency-dependent signal was recorded and raises the verdict from Unsupported. It does not establish that the signal is intrinsic: there is no holder or phase-pure run.

**Strongest reading.** A frequency-dependent χ'' signal near 30-36 K was recorded on the measured sample; that it is intrinsic, and goes beyond spin-glass behaviour, is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, d; Methods p. 22; SI p. 36
- **Would settle it:** AC data at one amplitude on the original and a phase-pure batch, with an empty-holder run.
- **Summary:** A frequency-dependent signal is recorded; its intrinsic origin is not shown, with no control run and unequal drive at high frequency.

### C-04: Arrhenius form for both temperatures

**Claim (verbatim).** "The frequency dependence of both T1 and T2 can be described by an activated Arrhenius form" (p. 10, SI 5.1)

**Internal evidence.** The T1 fit gives Ea = 128 meV (1.5e3 K, about 135 times kB T1) and τ0 = (0.2±1.2)e-60 s. Recomputed Ea from the end points: ln(330)/(1/10.88 - 1/11.33) = 1.59e3 K = 137 meV. The T2 fit (four points, reduced χ2 4.3) gives τ0 = 3e-8 s.

**Literature.** Arrhenius fits to spin glasses yield unphysical parameters; Vogel-Fulcher or critical slowing down are used instead [C-014].

**Alternatives.** Interacting-spin freezing described by Vogel-Fulcher.

**Standard practice.** Test Vogel-Fulcher or power-law forms (P-18). (P-11, P-18)

**Strongest reading.** A straight line fits ln τ against 1/T as a parametrisation, without physical meaning for T1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI pp. 45-47, Fig. S7; C-014
- **Would settle it:** Vogel-Fulcher or critical-slowing-down fit, and remove the barrier interpretation.
- **Summary:** The τ0 near 1e-61 s shows the T1 barrier is not physical.

### C-05: Weiss constant and moment

**Claim (verbatim).** "This analysis yields θ = −404(21) K and µeff = 2.76(6) µB per V3+" (p. 9, SI 5)

**Internal evidence.** The Husimi fit uses 50-335 K, entirely below |θ|. The absolute χm has an uncontrolled scale: optimised samples read about 1.5 times higher, the SI states a strong field dependence, AC χ' at 60 K (2.0) is about 1.4 times the DC value, and the VO2 mass is apparently not removed (about 10 %, or 5 % in µeff, 0.14 µB, against the quoted 0.06). The quoted errors are fit errors.

**Literature.** Pohle and Jaubert find the ansatz useful but show a case where a 300 K upper limit was too low for a conclusive θ [C-004].

**Alternatives.** Agreement with literature θ may be fortuitous.

**Standard practice.** Propagate mass, field and fit-window uncertainty (P-16). (P-16)

**Strongest reading.** The data are compatible with a large antiferromagnetic θ of the order reported earlier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6, SI p. 36, Figs. 2a, 2b, S2; C-004
- **Would settle it:** High-field DC χ to at least 600 K on a phase-pure sample.
- **Summary:** Error bars omit a scale uncertainty of tens of percent.

### C-06: Response differs from furnace samples

**Check.** Fig. 2a shows no step or kink at 38-57 K, unlike the furnace behaviour (transitions at 50 and 40 K in the abstract of Ref. [24] [C-009]). That the absent transition causes the difference is the natural reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-009
- **Summary:** No structural anomaly in χm.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
