# Phase 3: Group B, Near-field photovoltage method

### B-01: priority of THz near-field photovoltage on a superconductor

**Claim (verbatim).** "Here, we demonstrate the first application of THz near-field photovoltage nanoscopy in a superconductor" (Abstract)

**Internal evidence.** Asserted; a priority statement.

**Literature.** Two web searches found no earlier THz near-field photovoltage measurement on a superconductor. Near-field photocurrent imaging of a current-biased superconducting Nb structure has been reported in the mid-infrared [C-007]; the paper does not cite it. The claim is limited to THz, so it is not contradicted.

**Alternatives.** Not applicable.

**Standard practice.** A priority claim would normally cite the nearest prior work.

**Strongest reading.** First THz-frequency demonstration known to this review. Whether the measured signal is wholly near-field is judged under B-02. A search cannot prove priority, hence Low confidence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-007; paper: Abstract
- **Summary:** No earlier THz example was found; a mid-infrared near-field photocurrent study of Nb exists and is not cited.

### B-02: the signal is a near-field photovoltage

**Claim (verbatim).** "The measured quantity (the near-field photovoltage, 𝑉PV) is the change in the global voltage across the strip, detected at the tapping frequency Ω20–22, that results from the local near-field perturbation" (p.3)

**Internal evidence.** Detection is at the fundamental Ω ≈ 60 kHz, and the 3–100 kHz band-pass (p.9) excludes 2Ω ≈ 120 kHz. No approach curve, higher harmonic, retracted-tip-modulated, beam-off or off-resonance control is shown (P-4, P-12). In Fig. 1d the trace is about −0.6 ± 0.2 µV with the tip over the bare substrate on both sides of the strip, where no superconductor lies under the tip, and about the same at the strip centre, as is the baseline of Fig. 2b. This is consistent with a constant offset, which leaves the position dependence intact; Fig. 4d is shown after subtracting the off-strip average (p.6). The origin of the offset is not discussed. The broad response decays over about 5 µm from each edge, some 20 tip radii.

**Literature.** The paper's group states, for its own earlier work (ref. 20), that extracting only the first harmonic "sometimes can lead to far-field contributions" removable by a constant offset [C-002]. Ref. 21 uses the 2nd or 3rd harmonic to avoid far-field contributions [C-003], and ref. 14 uses the 2nd harmonic [C-001]. A near-field photocurrent study of a superconductor used the first or second harmonic [C-007], so first-harmonic detection has a precedent.

**Alternatives.** (i) Far-field or tip-body illumination modulated by the cantilever; (ii) electrical pickup of the tapping drive (a possible source of the offset); (iii) a tip-position-dependent far-field coupling that shapes the broad edge-to-centre profile. None is excluded by measurement. A constant offset would not affect peak widths, but the µm-scale profile could be non-local.

**Standard practice.** Demodulate at nΩ, n ≥ 2, or show the approach-curve decay (P-12). Required here because the far-field response of this film is large (A-02).

**Strongest reading.** Sharp features of 0.3–0.5 µm width are tied to the local tip position, the signal falls back to the off-strip level off the strip, and a constant offset can be subtracted. So part of V_PV is local. That the whole signal, in particular the µm-scale edge profile, results from the near field is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: p.9; C-002; C-003; C-001; C-007
- **Would settle it:** The same line scan demodulated at 2Ω (or approach curves at an edge, a peak and off-strip), and a beam-off scan.
- **Summary:** First-harmonic detection without harmonic, approach-curve or beam-off controls does not show that all of V_PV, especially the edge profile, is near-field.

### B-03: 300 nm resolution

**Claim (verbatim).** "achieving 300 nm spatial resolution at 2.52 THz" (Abstract)

**Internal evidence.** The peak at 12.52 µm has FWHM 320 nm in Fig. 2b and a mean of 297 nm over 15 currents (Fig. 2c). It stands about 0.8 µV above a baseline with about ±0.15 µV scatter.

**Literature.** Widths of about 100 nm are reported for near-field photocurrent at 10.6 µm with 25 nm tips [C-001]; 300 nm with a 250 nm radius tip is in proportion.

**Alternatives.** A topographic artefact: the AFM line in Fig. 1d is flat at the peak on the scale of the plot. Noise: excluded by persistence over currents (one map).

**Standard practice.** Resolution is normally measured on a known edge or structure (P-13). Not done; the number is the width of one unknown feature, which is an upper bound on the instrument response. The currents in Fig. 2c come from one map and share its scan noise.

**Strongest reading.** As written: features 300 nm wide are resolved, so the resolution at that location is about 300 nm or better.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. 2c
- **Summary:** A resolved feature of about 300 nm FWHM bounds the resolution from above.

### B-04: factor of 400

**Check.** λ = c/f = 119 µm, and 119/0.3 = 397, so "almost 400" is the ratio to the wavelength. The paper elsewhere puts the far-field limit at about 100 µm (ratio 333), and λ/2 = 59 µm would give 200. The improvement is two to three orders of magnitude either way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p.3
- **Summary:** 400 is the ratio to the wavelength; a diffraction limit of about 100 µm gives 330.

### B-05: 100–300 nm range

**Check.** The narrowest feature shown is about 300 nm (individual points 230–372 nm with ±40–80 nm errors). Nothing shows 100 nm, and the conclusion itself presents sub-100 nm as a future goal with sharper tips. Established: about 300 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** A scan across a sharp known edge.
- **Summary:** No data show resolution finer than about 300 nm with these tips.

### B-06: topography

**Check.** Read from Fig. 1d: flat top, step 310 ± 20 nm, width about 20 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1d shows a flat top and a step near 310 nm.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
