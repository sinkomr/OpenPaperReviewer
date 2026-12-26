# Group B: spin-electric susceptibility

### B-01: what the zero contours enclose

**Claim (verbatim).** "These rings enclose regions of high charge sensitivity, or hotspots, where the qubit resonance is highly sensitive to electric-field fluctuations." (p. 6)

**Internal evidence.** In Fig. 4b,c the closed dashed contours are beta = 0. Some interiors are strongly coloured (Q1, B2 and P2), others pale (for example Q2, P2). Recomputing beta at 30 mT from G and dG/dV (Eq. 12) over 80–100° in polar angle: the median |beta| inside the contour is below the median outside for all eight gate–qubit maps (for example Q2, P2: 0.008 against 0.30 MHz/mV; Q1, P1: 0.049 against 0.27). The largest |beta| inside is below the largest outside in seven of eight (Q2, B1 is the exception: 0.065 against 0.053). The comparison depends on the polar window: within 90° ± 5° the largest |beta| inside is comparable with or above the largest outside for three of the eight (Q1, P2: 0.128 against 0.127; Q1, B2: 0.19 against 0.23; Q2, B1: 0.065 against 0.030), while for Q2, P2 it is 0.015 against 0.35. The interiors are local extrema of opposite sign; for most gates they are not regions of high sensitivity compared with the rest of the map.

**Literature.** The sweet-line theory [C-003] describes zeros of the susceptibility as lines; it does not make their interiors hotspots by construction.

**Alternatives.** "Hotspot" could mean the local extremum inside a ring relative to the zero contour around it. That reading holds, but does not make the interior highly sensitive compared with the rest of the map for most gates.

**Standard practice.** A map of |beta| or of the total susceptibility identifies hotspots (P-19).

**Strongest reading.** The contours separate regions where each gate's beta has opposite sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c; Supp. Sec. 3–4 matrices
- **Would settle it:** a plot of |beta| with the contours, or a restated definition of "hotspot".
- **Summary:** For most gates |beta| inside the zero contours is smaller than outside, by the paper's own matrices; no conclusion rests on this sentence.

### B-02: sweet lines near the equator

**Check.** Recomputed beta = 0 contours span polar angles from 84° to 96° across the eight maps, inside 90° ± 10°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Zero contours recompute within 84–96°.

### B-03: agreement with homogeneous-strain theory

**Claim (verbatim).** "This observed topology is remarkably consistent with theoretical simulations of spin-orbit qubits in the presence of dominant homogeneous strain" (p. 6)

**Internal evidence.** No simulation of this device and no quantitative overlay.

**Literature.** The cited simulation [C-003] finds two sweet lines for side gates, but none for central-gate noise on a circular dot in homogeneous strain, and says sweet lines run close to the equator in inhomogeneous strain. Closed contours are observed here for every gate, including each plunger. Read as arXiv:2312.09840v2.

**Alternatives.** The observed concentration near the equator follows from the large ratio gz/gx,y in either strain case.

**Standard practice.** An overlay of the model for this geometry (P-11).

**Strongest reading.** Sweet lines near the equator are qualitatively as that theory describes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: Fig. 4
- **Would settle it:** a simulation of this gate layout with and without shear strain.
- **Summary:** Qualitative resemblance only; the cited model does not single out homogeneous strain for this topology.

### B-04: homogeneous strain inferred from small rotation ratio

**Check.** The eight |G'xz|/|G'zz| values recompute (0.49–5.54%); the analogous yz ratios checked for representative gates are also below 10%. The inference is worded as a suggestion and relies on the cited model's 10% and order-unity benchmarks, which were not re-derived.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ratios reproduce and support the hedged inference.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
