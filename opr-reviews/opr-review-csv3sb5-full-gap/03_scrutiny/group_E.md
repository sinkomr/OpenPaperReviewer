# Group E: Pair-density-wave test

### E-01: The 2×2 CDW cannot by itself diagnose a PDW

**Check.** The 2×2 CDW sets in near 94–95 K (A-02; refs. [2, 9, 10]), far above Tc, so a 2×2 modulation in the superconducting state does not need a PDW. Logic.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Descendant harmonics at 1/4, 3/4 and √3/4 QBragg

**Check.** Recomputed: with Qα = Gα/4, |±Qα| = QBragg/4 and −Qα + Gα = 3Gα/4, so the 4×4 harmonics fall at 1/4 and 3/4 QBragg; for Gα and Gβ at 120°, |Gα − Gβ| = √3 QBragg, so |Qα − Qβ| = √3/4 QBragg. These are the sets B and D of [C-004].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: The −0.15 mV map is "inside the superconducting gap"

**Claim (verbatim).** "Figure 3 shows a 60 × 60 nm2 topograph and the corresponding dI/dV map at −0.15 mV, inside the superconducting gap." (p. 3)

**Internal evidence.** The caption of Fig. 3 gives a lock-in modulation of Vrms = 100 µV, i.e. a peak excursion of ≈ 141 µV. Recomputed: the −0.15 mV map averages the conductance over ≈ −0.29 to −0.01 mV, reaching the coherence peak at 0.29 meV; the +0.15 mV map likewise. The nominal bias is inside the gap, but the measured signal includes weight from the gap edge. For comparison, the point spectra use 5 µV.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** The modulation should be small compared with the energy scale of the feature mapped (P-28).

**Strongest reading.** The maps are centred inside the gap but, with a 100 µV rms modulation, integrate up to the coherence-peak energy.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption
- **Would settle it:** maps at ±0.15 mV with a modulation of ≤ 20 µV, or a statement of the effective energy window.

### E-04: 2×2 CDW amplitude 0.7–0.8% of mean conductance and 10% of corrugation

**Check.** These values set the normalization of Fig. 4(d) and of the thresholds. They are stated, with the fitting method in the End Matter, and the 2×2 peaks are clearly visible in Figs. 3(c), 4(a,b). No uncertainty is given (P-3). Accepted as the paper's measurement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Fitted amplitudes below noise for all families and channels

**Claim (verbatim).** "The fitted amplitudes lie below the noise level for all three families in every channel [Fig. 4(d)]." (p. 3)

**Internal evidence.** Fig. 4(d) read at 400 dpi: topograph — 1/4 family ≈ 0.08 (noise ≈ 0.33), 3/4 ≈ 0.15 (≈ 0.32), √3/4 ≈ 0.08 (≈ 0.22); dI/dV −0.15 mV — 1/4 ≈ 0.28 (≈ 0.30), 3/4 ≈ 0.07 (≈ 0.50), √3/4 ≈ 0.03 (≈ 0.25); dI/dV +0.15 mV — 1/4 ≈ 0.28 (≈ 0.30), 3/4 ≈ 0.05 (≈ 0.48), √3/4 ≈ 0.04 (≈ 0.22). All points lie below their bars, as stated. The 1/4 QBragg family in both conductance maps sits at about 93% of its 99th-percentile noise level, in two separately acquired maps. The Fourier images (Fig. 4(a)) show an isotropic ring near |q| ≈ 0.5 nm⁻¹, close to 1/4 QBragg (≈ 0.52 nm⁻¹ for a0 ≈ 0.55 nm); the random-q noise estimate at that magnitude includes this ring.

**Literature.** None needed.

**Alternatives.** The near-threshold values at 1/4 QBragg could be noise from the ring or a weak modulation near the detection limit; the data do not distinguish them, and the paper's criterion (99th percentile) is applied consistently.

**Standard practice.** The procedure (random-q noise, exclusions, injection tests) is well described (P-11, P-21, P-39–P-41). Reporting the largest of several fitted vectors against the 99th percentile of single-vector fits is a reasonable family-wise criterion.

**Strongest reading.** The claim as written; with the note that the 1/4 QBragg amplitudes in both maps are close to, though below, their noise levels.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,d); End Matter p. 8

### E-06: Detection thresholds 0.3–0.6 × 2×2 CDW amplitude

**Claim (verbatim).** "Detection thresholds range from 0.3 to 0.6 times the 2 × 2 charge-density-wave amplitude, depending on the map and wave-vector family." (Abstract)

**Internal evidence.** The injection procedure (20 random q, random phase, 19/20 recovered above noise) is described precisely in the End Matter. The thresholds themselves are not plotted or tabulated; only the noise levels (0.22–0.50 in Fig. 4(d)) are shown. Thresholds somewhat above the noise levels, i.e. 0.3–0.6, are what the procedure should give, so the range is consistent with the plotted noise. Recomputed in absolute terms: 0.3–0.6 × (0.7–0.8%) ≈ 0.2–0.5% of the mean in-gap conductance.

**Literature.** [C-004] gives no predicted amplitude in these units, so the thresholds cannot be compared with theory; the paper says this (E-08).

**Alternatives.** The thresholds apply to one 60 × 60 nm² field of view in one sample, at two biases.

**Standard practice.** A table of thresholds per channel and family, with the trial-to-trial spread, would make the number checkable (P-2, P-4).

**Strongest reading.** The claim as written, for this field of view; the per-case values are not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d); End Matter p. 8

### E-07: No signature of descendant bidirectional 4×4 order in the topograph or ±0.15 mV maps

**Claim (verbatim).** "In a separate test for a proposed pair-density wave, we detect no signature of descendant bidirectional 4 × 4 charge order in the topograph or the dI/dV maps at ±0.15 mV." (Abstract)

**Internal evidence.** E-05 and E-06: in all three channels and all three wave-vector families, fitted amplitudes lie below the noise level; Fig. 4(c) linecuts show no peaks at 1/4 or 3/4 QBragg along the two directions free of the 4a0 modulation. The claim is restricted to these channels.

**Literature.** [C-002] reported 3/4 QBragg peaks in conductance maps near the gap edge and in gap maps, absent in topography; [C-005] found 3/4 QBragg peaks whose spectra follow the averaged DOS and no PDW support. The present null in the topograph agrees with [C-002]'s absence there; the conductance-map regime differs (E-09).

**Alternatives.** A modulation weaker than the threshold, at other biases, in gap maps Δ(r), in other fields of view, or above Tc would not be detected; the paper states the first three (E-08). One field of view in one sample (P-20, P-43).

**Standard practice.** Gap maps or energy-resolved maps through the coherence peaks are the more direct PDW test (P-13); not needed for the claim as worded.

**Strongest reading.** The claim as written, for one 60 × 60 nm² field of view of one high-RRR sample; the 1/4 QBragg amplitudes in both conductance maps are near the noise level.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c,d); C-002; C-005

### E-08: Thresholds quantify sensitivity, not the static order

**Check.** A limitation correctly drawn: the STM contrast at a wave vector depends on energy [C-004], so a threshold at two biases does not bound the order parameter. Supported as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-09: A peak near 3/4 QBragg alone does not establish a PDW

**Claim (verbatim).** "A peak near 3/4 QBragg alone does not establish a PDW; the relevant signature is bidirectional descendant charge order." (Discussion p. 5)

**Internal evidence.** The End Matter derives why the 2×2 CDW and a 3/4 QBragg peak can arise without a PDW. The first clause is a fair general statement.

**Literature.** [C-002]'s PDW evidence was not a Fourier peak alone: it reported modulations of the gap Δ(r) (≈ 7% of the average gap), coherence-peak height and zero-bias conductance at 3/4 QBragg. [C-005] proposes as robust PDW signatures "a modulation at a wave vector Q absent in the normal state" or one whose energy dependence differs from the averaged spectrum, which is a different criterion from "bidirectional descendant charge order". [C-004] predicts descendant orders but does not make them the only signature.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** A Fourier peak near 3/4 QBragg alone does not establish a PDW; bidirectional descendant charge order is one diagnostic signature, alongside gap-magnitude modulation, which this paper did not measure.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion p. 5; C-002; C-004; C-005
- **Would settle it:** gap-magnitude maps Δ(r) analysed at the same wave vectors on the same field of view.

### E-10: Greenberg et al.'s 3/4 QBragg peaks followed the averaged DOS

**Check.** [C-005] states that CDW-peak-selected spectra "closely track the spatially averaged density of states" and "do not support an additional PDW modulation within our sensitivity"; it analyses Q3/4 and Q*3/4 peaks. The citation is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-11: Jin et al. Fig. 3(d): LDOS Fourier amplitude varies with energy

**Check.** [C-004] Fig. 3(d) shows ρ(q, ω) for the descendant orders, and the text says the √43 order should appear "as long as the frequency ω is chosen properly". Accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-12: Origin of the unidirectional 4a0 modulation not established

**Check.** A limitation; Fig. 3(a,c) shows the modulation in both topograph and conductance map and nothing in the paper determines its origin. Supported as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group E summary

- Verdicts: 10 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
