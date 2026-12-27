# Group D: Corbino bulk resistivity

Re-read for this group: p.6 para 3 to p.8 para 2; Figs. 3 and 4; S2.

Values read from the figures: Fig. 3, peak ratios ρb/ρb,max(untrained down-sweep): 4.2 K: Vg,min = 0 V ≈ 0.9, −0.5 V ≈ 4.0, others 2.3–2.9; 30 K: 0 V ≈ 1.25, −0.5 V ≈ 2.7, others ≈2.0–2.3; 60 K: 0 V ≈ 1.55, −0.5 V ≈ 2.2, others ≈2.0–2.2. Fig. 4(b): ratio ≈4.0 at 4.2 K, ≈2.2 at 60 K, ≈1.6 at 80 K, ≈1.3 at 95 K. Fig. 4(a) inset: at 80 K, trained ρb,max ≈ 0.02 MΩ/□, untrained ≈ 0.012 MΩ/□. Fig. 4(c): Egap between ≈35.5 and ≈38.9 meV with error bars of ≈1–4 meV (largest at −5 V and 0 V).

### D-01: Training increases the maximum bulk resistivity at all temperatures shown

**Check.** In Fig. 3 every trained up-sweep peak exceeds the untrained down-sweep reference at 4.2, 30 and 60 K, as stated. The Vg,min = −0.5 V curve also exceeds the Vg,min = 0 V up-sweep at each temperature (≈4.4×, ≈2.2× and ≈1.4×), so the increase is not only an up/down-sweep difference. The observation as worded is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Fourfold at 4.2 K, gains persisting to at least 80 K

**Claim (verbatim).** "Corbino measurements reveal a fourfold higher maximum bulk resistivity at 4.2 K, with gains persisting to at least 80 K." (abstract)

**Internal evidence.** Fig. 4(b) gives ≈4.0 at 4.2 K and ≈1.6 at 80 K relative to the untrained down-sweep. Two features of the baseline affect what the high-temperature numbers mean. (i) At 30 and 60 K, the least-trained up-sweep (Vg,min = 0 V) is already ≈1.25 and ≈1.55 times the down-sweep (Fig. 3b, c), so part of the elevated-temperature ratio is up/down-sweep hysteresis rather than training; relative to the Vg,min = 0 V up-sweep the training gain at 60 K is ≈1.4. The 80 K equivalent is not shown. (ii) S2: "Before each change of temperature, the gate voltage was returned to 0 V, and the training procedure was then repeated at the new temperature." The device is not described as reset to a pristine state, so the "untrained" down-sweep at T > 4.2 K follows training at lower temperatures. At 4.2 K, the Vg,min = 0 V up-sweep (≈0.9) is below the down-sweep, so the fourfold gain there is a training effect. No uncertainties are given on the ratios; the scatter of Fig. 4(b) is ≈±0.2.

**Literature.** Ref. [12] reports that hysteresis between up- and down-sweeps grows with temperature in this platform [C-004], consistent with feature (i).

**Alternatives.** Sweep-direction hysteresis (not excluded at T > 4.2 K, see above); sample history from earlier training (not excluded); contact resistance at high T (A-07; would reduce ratios, so not an explanation for a gain).

**Standard practice.** State the reference state and show the history-independence of the baseline, e.g. by warming to reset traps (P-6, P-29).

**Strongest reading.** At 4.2 K training raises ρb,max about fourfold. At 60–95 K the trained up-sweep remains ≈1.3–2.2 times the down-sweep, of which a part (≈1.4× at 60 K) is attributable to training beyond the sweep direction; how much of the 80 K gain is training is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b, c) (Vg,min = 0 V curves); Fig. 4(b); S2 (temperature protocol)
- **Would settle it:** Report the gain at each temperature relative to the least-trained up-sweep, and repeat the high-temperature series from a pristine (warmed) state.

### D-03: 300 %, 120 % and 60 % at 4.2, 60 and 80 K

**Check.** Fig. 4(b) ratios of ≈4.0, ≈2.2 and ≈1.6 correspond to the stated 300 %, 120 % and 60 %, relative to the untrained down-sweep as defined in the caption. The interpretation of the high-temperature numbers is assessed under D-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Extracted gap unchanged and close to 39 meV

**Claim (verbatim).** "Importantly, the extracted bulk gap energy remains approximately unchanged upon gate training and close to the calculated value of 39 meV (Fig. 4(c))." (p.7)

**Internal evidence.** Fig. 4(c): all seven values lie within ≈35.5–38.9 meV with overlapping error bars; "approximately unchanged" holds within the stated spread. The fit range (80–110 K) lies beyond the data shown in Figs. 4(a, b), so the Arrhenius plots themselves are not shown. The Arrhenius form is not stated; the comparison with a 39 meV band gap is meaningful only if ρ ∝ exp(Egap/2kBT), the convention of Ref. [19] [C-001]. The error bars reflect fit-window shifts, not measurement noise.

**Literature.** Ref. [36]: in the ideal case "a two-dimensional band-gap insulator has an activation energy for conductivity equal to half the band gap" [C-002], and with strong disorder only the highest-temperature regime reflects the gap; the 80–110 K window is the natural place for that regime. Ref. [19] found Δ = 26 ± 1 meV, equal to the calculated gap, in a similar wafer by the same method [C-001].

**Alternatives.** Contact resistance at 1.5–3 kΩ device resistance would flatten the slope (lower Egap); the near-agreement with 39 meV argues against a large effect.

**Standard practice.** Show the Arrhenius plots and state the fitting form (P-24, P-11).

**Strongest reading.** As stated, within the stated fit spread, assuming the factor-2 convention.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: Improved bulk insulation without change in gap, consistent with suppressed disorder-assisted conduction

**Claim (verbatim).** "Corbino measurements thus directly establish improved bulk insulation persisting to elevated temperatures without a corresponding change in the extracted gap, consistent with suppressed disorder-assisted conduction." (p.7)

**Internal evidence.** The Corbino geometry does measure bulk without edge shunting. "Persisting to elevated temperatures" inherits the baseline issues of D-02. That the gap is unchanged while ρ rises does point away from a band-structure change and toward a change in the prefactor or in sub-gap conduction; "consistent with" is the right strength.

**Literature.** Refs. [36], [57] link Coulomb disorder to bulk conduction (C-002 opened).

**Alternatives.** A training-induced shift of where the resistance maximum sits relative to the CNP (Fermi-level pinning differences) would also change ρb,max at fixed gap; not tested.

**Standard practice.** As D-02.

**Strongest reading.** Bulk insulation is improved at 4.2 K, and the trained state remains more resistive than the down-sweep up to 95 K, at unchanged activation gap; the attribution is a consistent hypothesis.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Figs. 3, 4; S2
- **Would settle it:** As D-02.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (F-03, F-04), D-04 (E-06)
- Registry changes made in this phase: none
