# Phase 3: Group A, Topography

### A-01: roughness values

**Claim (verbatim).** "For this surface, Ra = 6.7 nm and Rq = 8.3 nm." (Sec. III.A, p. 2)

One 5 µm scan; no levelling procedure or scan-to-scan spread is given (P-2, P-6). The values are mutually plausible (Rq/Ra = 1.24; a Gaussian height distribution gives 1.25).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, p. 2
- **Summary:** Reported AFM values; Rq/Ra = 1.24 is ordinary.

### A-02: corrugated morphology

**Claim (verbatim).** "A characteristic corrugated surface morphology of Nb films on Cu is identified, with mesoscopic features comparable to the London penetration depth and coherence length" (Abstract)

Fig. 1(a) shows parallel ridges and Fig. 1(b) a period of about 150 nm and depth of about 15 nm, both of the order of λ ≈ 29 nm and ξ0 ≈ 40 nm [C-003] within a factor of five. A scan-direction or tip artefact is unlikely for ridges running diagonally with a second domain at lower left, though no rotated scan is shown. Only one film is measured (P-10); that the morphology is common among Nb/Cu films rests on refs [17, 19, 20], not opened here.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-003
- **Summary:** The AFM image shows corrugations at tens to hundreds of nm.

### A-03: wavelength

**Claim (verbatim).** "The corrugations have a wavelength of ≈150 nm" (Sec. III.A, p. 2)

Troughs read from Fig. 1(b) lie at d ≈ −115, 47 and 185 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.A, p. 2
- **Summary:** Fig. 1(b) troughs are 138–162 nm apart.

### A-04: corrugation depth

**Claim (verbatim).** "and an amplitude of ≈30 nm." (Sec. III.A, p. 2)

**Internal evidence.** In Fig. 1(b), rendered at 600 dpi with a z axis of ±20 nm, the crests sit near +7 to +8 nm and the troughs near −7 to −9 nm: peak to valley 15 ± 3 nm (reading), about half the stated value, and a half-amplitude near 8 nm. The flanks slope at roughly 7° and 15°.

**Alternatives.** The profile is averaged over a thin strip and may sit on a shallow patch. A triangle wave with Ra = 6.7 nm would have δ = 4Ra ≈ 27 nm, but Ra of the whole scan also contains longer-wavelength undulation, so it does not fix the groove depth. The slope map median (≈10°) with a 150 nm period implies δ = (λ_w/2)·tan θ ≈ 13 nm, agreeing with the profile.

**Strongest reading.** Typical corrugations are about 15 nm deep; some features are deeper, up to about 30 nm.

**Effect.** At ξ = 40 nm my recomputation of the paper's periodic model gives η ≈ 0.87 for δ = 16 nm, θ = 13°, against 0.79 for δ = 30 nm, θ = 22°.

**Severity.** Minor: the η and β maps take δ(r) from the topography (Secs. III.C, III.D), not from this number, and depths of about 15 nm remain comparable to λ (Sec. V).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, p. 2
- **Would settle it:** A histogram of groove depth and flank angle over all scans, with the statistic behind 30 nm.
- **Summary:** The only line profile shows about 15 nm peak to valley.

### A-05: slope angles

**Claim (verbatim).** "Fig. 1 (c) presents a mosaic-like map of slope angles reaching above 30°." (Sec. II / III.A, p. 2)

The colour bar extends to about 34°. Converting pixel colours back to angle gives a median near 10°, 95th percentile near 22° and only about 0.02 % above 30°, so 'reaching above 30°' is true of a maximum and not of the typical flank. Tip half-angles allow such slopes to be imaged; 9.8 nm pixels and a <10 nm tip limit how sharp a trough can be resolved (P-14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II / III.A, p. 2
- **Summary:** The map reaches about 34°, in a very small fraction of pixels.

### A-06: internal angle

**Claim (verbatim).** "because of the corrugated topography, the internal angle at the corrugation trough is larger than that encountered in the electropolished case." (Sec. II, p. 2)

A periodic groove has interior angle π + 2θ and a sloped step π + θ, so the statement holds at equal θ. Film flanks have median θ ≈ 10° (angle π + 20°); electropolished steps with θ above 20° would have a larger internal angle [C-002].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 8-10; C-002
- **Would settle it:** Compare the measured angle distributions of the two surfaces.
- **Summary:** True at equal slope angle, not for any pair of measured defects.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
