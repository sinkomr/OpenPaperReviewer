# Phase 3, Group D: Dependence on SAW harmonic

Passages re-read: p. 8–9 and Fig. 4 with caption; Fig. 1(b) harmonic frequencies; Fig. 2(b) and the Kittel parameters (p. 4–5). Fig. 4 was cropped from the 300 dpi render of p. 9; x-calibration 2.54 px/Oe from the 100 and 200 Oe ticks, giving ± 1 Oe for positions.

Kittel resonance fields used below, computed from the paper's own γ = 2.8 GHz/kOe and 4πM_eff = 6.9 kOe, H = [−4πM_eff + √((4πM_eff)² + 4(f/γ)²)]/2:

| Harmonic | f (Fig. 1b) | H_res (Kittel) | Field range plotted in Fig. 4 | Arrow in Fig. 4 |
|---|---|---|---|---|
| 7th | 2.24 GHz | 91.5 Oe | ≈ 30–122 Oe | 92.7 Oe |
| 9th | 2.88 GHz | 150.1 Oe | ≈ 120–198 Oe | 150.2 Oe |
| 11th | 3.52 GHz | 221.9 Oe | ≈ 171–290 Oe | ≈ 215–221 Oe |

Example, 7th: f/γ = 2.24/2.8 = 0.800 kOe; H = [−6.9 + √(47.61 + 2.56)]/2 = (−6.9 + 7.083)/2 = 0.0915 kOe.

### D-01: No feature at the 7th and 9th harmonics

**Check.** In Fig. 4 the 7th-harmonic trace (≈ 30–122 Oe) and the 9th-harmonic trace (≈ 120–198 Oe) are flat at 0 dB within about ± 0.05 dB. The observation is as stated. Its meaning is D-02 and D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both traces are flat within about ±0.05 dB over their plotted ranges.

### D-02: The 7th (and 9th) harmonic frequency does not satisfy the FMR condition

**Claim (verbatim).** "indicating that the corresponding SAW frequency does not satisfy the ferromagnetic resonance condition under the experimental conditions employed in this work." (p. 8)

**Internal evidence.** The in-plane Kittel relation of Fig. 2(b) has a resonance field for every frequency, rising monotonically from H = 0. With the paper's own parameters the 7th harmonic (2.24 GHz) resonates at 91.5 Oe and the 9th (2.88 GHz) at 150.1 Oe. Both fields lie inside the ranges plotted for these harmonics in Fig. 4, and Fig. 4's own dashed arrows sit at 92.7 ± 1 and 150.2 ± 1 Oe, the computed resonance fields. So under the conditions of Fig. 4 the 7th and 9th harmonics do satisfy the FMR condition, and no feature appears there. The Fig. 4 caption repeats the claim ("because their frequencies do not satisfy the ferromagnetic resonance condition within the investigated magnetic-field range").

**Literature.** Not needed; the contradiction is internal. For comparison, Zhao et al. [C-001] report SAW-FMR features at several harmonics of one device (5th, 7th and 11th) at their respective Kittel fields.

**Alternatives.** The authors could intend a different field angle, or a different M_eff, for the SAW measurements than for Fig. 2(b); the paper says neither, and it uses the Fig. 2(b) curve for the 11th harmonic.

**Standard practice.** Compute the expected resonance field for each harmonic and show the data around it (P-17), which Fig. 4 in fact does.

**Strongest reading.** At the 7th and 9th harmonics no feature was observed at or near the fields where the Kittel relation places FMR.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), p. 4–5; Fig. 4 arrows and field ranges, p. 9; Fig. 1(b)
- **Would settle it:** The Kittel fields the authors computed for the 7th and 9th harmonics, and an explanation of why no feature appears there.
- **Summary:** The paper's Kittel parameters put the 7th and 9th resonances at 92 and 150 Oe, inside their scanned windows, where Fig. 4's own arrows sit.

### D-03: Only the 11th harmonic intersects the resonance curve within the field window

**Claim (verbatim).** "Within the experimentally accessible magnetic-field window, only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside the resonance condition." (p. 9)

**Internal evidence.** As computed above, all three harmonics intersect the Kittel curve at fields (91.5, 150.1 and 221.9 Oe) inside the window of Fig. 4 (≈ 10–300 Oe), and inside each harmonic's own scanned range. The Fig. 2(b) data themselves start at 220 Oe and the fit curve is drawn down to H = 0, so the lower fields are on the paper's own curve. Nothing in the paper states a field window that would exclude 92 or 150 Oe.

**Literature.** Not needed.

**Alternatives.** As in D-02.

**Standard practice.** As in D-02.

**Strongest reading.** Only the 11th harmonic shows a feature; all three intersect the resonance curve within the window.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); Fig. 4; p. 9
- **Would settle it:** As for D-02.
- **Summary:** All three harmonics cross the paper's Kittel curve inside the plotted field window, at 92, 150 and 222 Oe.

### D-04: 11th-harmonic peak at the Kittel field

**Claim (verbatim).** "In contrast, the eleventh harmonic displays a pronounced and highly localized transmission enhancement centered at the magnetic field predicted by the Kittel dispersion." (p. 8)

**Internal evidence.** Peak at 220.7 ± 1 Oe in Fig. 4; Kittel prediction at 3.52 GHz, 221.9 Oe; conventional FMR dip at 217 ± 5 Oe (Fig. 2(a)). The positions agree within reading uncertainty. "Pronounced and highly localized" is borne out: ≈ 3.8 dB on a ± 0.05 dB baseline, FWHM ≈ 11 Oe. The sign and the magnitude depend on the undefined ΔS21 (C-01), but Fig. 3(a) shows the same field-localized maximum in the Co device's own S21. Whether the transmission concerned is acoustic is judged in C-06.

**Literature.** Not needed for the position comparison.

**Alternatives.** None that would move the coincidence of positions.

**Standard practice.** An uncertainty on the peak field would be usual (P-3); the agreement is well inside any plausible one.

**Strongest reading.** The claim as written, for the comparison of positions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 2(a)–(b)
- **Summary:** Peak at 220.7 ± 1 Oe against a Kittel prediction of 221.9 Oe at 3.52 GHz.

### D-05: Not a trivial field dependence

**Check.** A single peak ≈ 11 Oe wide on a flat baseline cannot come from a smooth, monotonic field dependence of the transmission, and the bare device shows none (C-04). The sentence claims no more than this. What the feature is remains open (C-03, C-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A narrow peak on a flat baseline excludes a smooth background field dependence.

### D-06: Enhancement requires both the acoustic and the FMR condition

**Claim (verbatim).** "Instead, it establishes that efficient phonon transport enhancement requires simultaneous fulfillment of both the acoustic excitation condition and the ferromagnetic resonance condition." (p. 8)

**Internal evidence.** The argument rests on the 7th and 9th harmonics lacking the FMR condition. They do not lack it (D-02, D-03): both are transmitted acoustic harmonics (Fig. 1(b)) and both meet the Kittel condition inside their scanned windows, yet show nothing. So both conditions were met at three harmonics and a feature appeared at one. The data are consistent with the conditions being necessary, but they show the conditions are not sufficient.

**Phase 7 defence pass (verdict Unsupported → Partially Supported, confidence High → Medium).** The authors can reply that within the 11th-harmonic data the feature appears only at the Kittel field (Fig. 4, p. 9; peak at 220.7 Oe on a flat baseline over ≈ 171–290 Oe) and only inside the acoustic passband (Fig. 3(c), p. 7). That is evidence of necessity within one harmonic, independent of the 7th/9th argument. The claim therefore holds in the narrower form: at the 11th harmonic the enhancement appears only where both conditions are met. That the two conditions, together, determine where the enhancement occurs is not shown, since they are met at the 7th and 9th without one.

**Literature.** Not needed.

**Alternatives.** A further condition (frequency-dependent coupling, angle, a property of the 11th-harmonic passband) decides where the feature appears.

**Standard practice.** Test the feature at several frequencies within the 11th passband and at other harmonics with the field swept across each Kittel point (P-13).

**Strongest reading.** At the one harmonic where a feature is seen, it lies at the FMR condition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 4; Fig. 1(b); Fig. 2(b)
- **Would settle it:** Field sweeps through the Kittel point at several harmonics and at several frequencies in each passband.
- **Summary:** At the 11th harmonic the feature needs both conditions; the 7th and 9th meet both and show nothing, so they are not sufficient.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate (after Phase 7: D-06 changed from Unsupported)
- Claims that other groups depend on: D-02, D-03, D-04
- Registry changes made in this phase: none
