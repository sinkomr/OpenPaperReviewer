# Group A: the measurement

### A-01: resonance count

**Check.** Fig. 1a shows the loss spectrum with the extracted positions. Ref. [19], the group's own survey, gives 128 resonances in 0.49–29.82 G [C-005]; the one-unit difference is not explained and changes no conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. 1a; differs by one from the companion survey's count.

### A-02: broad resonance near 22 G

**Check.** Fig. 1a shows a broad, deep loss feature centred near 22 G, and the branch in Fig. 1b reaches -0.023 MHz at 21.05 G. An earlier experiment found the same feature at B0 = 21.91(5)–22.0(4) G [C-002]. The paper gives no line-shape fit; Ref. [19] uses a shorter hold (200 ms) there than the "typically 500 ms" quoted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the data and consistent with earlier work.

### A-03: differential magnetic moment

**Claim (verbatim).** "A linear fit to these points yields a differential magnetic moment 𝛿𝜇 = 0.108(3) 𝜇B, i.e. only 0.54 % of the magnetic moment of the open channel" (p. 2)

**Internal evidence.** Reviewer's refit of the 43 squares read from the vector graphics of Fig. 2: 0.110 μB (statistical 0.001), agreeing with 0.108(3). 2·gJ·J = 19.86 and 0.108/19.86 = 0.54 %. The fit leaves 43 kHz rms (maximum 0.10 MHz; no per-point uncertainty is stated to compare it with), and slopes in separate field windows run from 0.09 to 0.14 μB. The number is therefore an average slope.

**Literature.** Ref. [36] already fitted this state near threshold and found 0.128(5) μB from about 17 to 21 G [C-002]. The paper cites [36] only for the loss feature.

**Alternatives.** Avoided crossings bend the branch; the paper removes those points.

**Standard practice.** An earlier value should be quoted and compared (P-24).

**Strongest reading.** As written: an average δμ of about 0.11 μB, well below gJ μB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Refit gives 0.110 μB; earlier measurement of 0.128(5) μB is not discussed.

### A-04: open-channel dominance

**Claim (verbatim).** "Coupled-channel calculations confirm that this state is dominated by the open channel." (p. 1–2)

**Internal evidence.** No channel fraction or wave function appears in the paper. The data give one rigorous constraint (reviewer's derivation): dE/dB = gJ μB ⟨m1+m2+16⟩, so δμ = 0.108 μB means ⟨Δm⟩ = 0.087, and at least 91 % of the state is in the |-8,-8⟩ spin manifold. That manifold includes ℓ = 2 and 4, so the ℓ = 0 weight needs theory.

**Literature.** Ref. [30] Table III gives 86 % s-wave |-8,-8⟩ at k = 1, B = 8.795 G, and 26 % for a second C12 solution that it rejects [C-001].

**Alternatives.** A closed d-wave state of the same spin manifold also has small δμ; the broad resonance and [30] argue against it.

**Standard practice.** Quote the fraction for the parameters actually fitted (k = 0.625), across the field range (P-11).

**Strongest reading.** Supported with [30]; the fraction for the fitted k is not given. The reviewer's dipole-only run (k = 0) gives about 0.57, still the largest component.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** δμ and the companion calculation support it, though no fraction is given for the fitted parameters.

### A-05: "halo" character

**Claim (verbatim).** "we identify an open-channel-dominated halo state" (abstract)

**Internal evidence.** The paper defines halo states as those "whose size exceeds the van der Waals length" (p. 1), about 80 a0. It computes no size. Reviewer's calculation: one s-wave channel with -C6/r^6 (C6 = 2250 a.u.) and a hard wall near 18 a0 placed so that a level sits at the measured energy. ⟨r⟩ is about 125 a0 at |E| = 3.1 MHz (0.9 G), 205 a0 at 0.46 MHz (18 G) and 290 a0 at 0.15 MHz (20 G), so it exceeds the van der Waals length over the whole range. The asymptotic estimate ⟨r⟩ = 1/(2κ) (42 a0 at 0.9 G) does not apply there, because |E| is about E_vdW = h × 3.5 MHz.

**Literature.** The universal halo needs a ≫ ā and |E| ≪ E_vdW [C-003]. The low-field points do not meet this stricter condition.

**Alternatives.** The last bound level of the entrance channel is what the paper calls it. The fraction of the wave function beyond the classical turning point rises from about 0.36 at 0.9 G to 0.56 at 20 G in the same calculation, so its halo character strengthens towards threshold.

**Standard practice.** State the computed size and where the universal regime holds (P-22).

**Strongest reading.** As written, on the paper's own definition. The single-channel calculation leaves out the closed channels and higher partial waves.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Meets the paper's size criterion over the range, though the universal halo regime holds only near threshold.

### A-06: measurement uncertainties below 10 kHz

**Claim (verbatim).** "the contribution of the measurement uncertainties, below 10 kHz, is negligible." (End Matter)

**Internal evidence.** The sentence, and the Fig. 3 caption, give the measurement uncertainties' contribution to the uncertainty of the RMS deviation, not the uncertainty of each energy. No per-point uncertainty, spectrum, line shape, fit, field calibration or systematic budget is shown, so the figure cannot be checked.

**Literature.** The energies of Ref. [36], same state, are deeper by about 0.05–0.09 MHz: near 17.5 G about -0.65 MHz against -0.58 MHz here; near 18 G -0.55 against -0.46; near 21 G -0.075 against -0.023 (read from its Fig. 3a, ± 0.02 MHz) [C-002].

**Alternatives.** Field-calibration offset (about 0.3–0.5 G would be needed at this slope), different line-shape models (field versus light modulation), density shifts. Nothing in the paper addresses them.

**Standard practice.** Example spectrum, fit model, field calibration, systematic budget (P-5, P-8, P-9, P-24).

**Strongest reading.** Propagated statistical errors may move the RMS by less than 10 kHz; systematic errors are not addressed. The effect on the fitted k is limited, since the model residuals are about 0.12 MHz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: End Matter; C-002
- **Would settle it:** an uncertainty budget and a direct comparison with the Ref. [36] energies.
- **Summary:** No energy uncertainties or budget are given, and earlier energies for this state differ by 50–90 kHz.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
