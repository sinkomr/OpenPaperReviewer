# Group D: Out-of-plane response and model

### D-01: Non-convex CCC observed

**Claim (verbatim).** "We observe pronounced non-convex shape deformations of the CCC under perpendicular magnetic fields" (Abstract; Sec. IV, Fig. 4)

**Internal evidence.** Fig. 4(d) at 800 µT has concave edges; Fig. 4(a) is convex. Device 1 (Fig. S4) does not reach non-convexity, which the paper states.

**Literature.** Not needed.

**Alternatives.** Remanent field (Suppl. VI) would shift the field label, not the observed shapes.

**Standard practice.** Seen in one of two devices (P-12).

**Strongest reading.** Observed in device 2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, S4
- **Summary:** Fig. 4(c–e) show clearly non-convex contours in device 2; device 1 shows none, as stated.

### D-02: Not single-junction suppression

**Check.** sin(0.267π)/(0.267π) = 0.89 for a 3 mT period, against a contour roughly halved. A field offset (Suppl. VI) of up to 800 µT would at most give about 1.6 mT, a factor sinc ≈ 0.6, so the individual-junction effect alone still does not give the concave shape.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S6(b)
- **Summary:** At 0.8 mT the single-junction suppression is only about 11%, far less than the contour change.

### D-03: 800 µT as one flux quantum

**Claim (verbatim).** "This field approximately corresponds to the penetration of a single magnetic flux quantum through the effective area of the entire trijunction, including flux-focusing effects." (Sec. IV, p. 5)

**Internal evidence.** Φ0/(800 µT) = 2.6 µm², which matches Table S1's 2.5 µm² for device 2, but no measurement or calculation of that area is given. The data are restored by 1900 µT and mirror about 800 µT (600 vs 1000 µT), a period of about 1.6 mT, so 800 µT would be Φ0/2 and the area about 1.3 µm². With 2.5 µm², 800 µT is Φtri = 0.97 Φ0, where the model (Eq. S6) predicts an essentially undeformed contour.

**Literature.** [36] (C-006) uses fitted effective areas with flux focusing, showing such areas can differ from geometry.

**Alternatives.** A distribution of loops (paper's suggestion), phase gradients inside junctions, or a field offset; none is tested.

**Standard practice.** A period measurement over more than one cycle would fix the area (P-14, P-3).

**Strongest reading.** The deformation peaks near 800 µT; the flux it corresponds to is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Eq. S6, Table S1, Fig. 4
- **Would settle it:** Fine B⊥ sweep of the contour over at least two periods with a zeroed magnet.
- **Summary:** The area that makes 800 µT one flux quantum is not independently determined, and the sequence itself suggests half a quantum.

### D-04: Model and device flux values

**Check.** The model half is correct (Fig. 5d). The device value depends on A = 2.5 µm²; with 1.3 µm² there would be no discrepancy. The authors state the mismatch and offer a multi-loop explanation as a possibility only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** As for D-03.
- **Summary:** The model value follows from its definition; the device value rests on the unverified area (D-03).

### D-05: Cyclic reversal

**Check.** Visual comparison of Fig. 4(c) and (e), and (f). Only six fields, so the sequence is coarse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** 600 and 1000 µT contours are approximately inversion images; 1900 µT is convex again.

### D-06: Deformation reflects loop flux

**Claim (verbatim).** "We observe pronounced non-convex shape deformations of the CCC under perpendicular magnetic fields that reflect the flux buildup in the loop formed by our trijunctions" (Abstract)

**Internal evidence.** Fig. 5 reproduces contour → non-convex → restored as Φtri rises; Fig. 4 shows the same order, with reversal about the maximum (D-05). Single-junction suppression cannot produce it (D-02).

**Literature.** Flux-threaded three-junction networks are used in [36] (C-006).

**Alternatives.** Phase gradients within extended junctions or remanence could change the field scale; neither offers a competing account of the cyclic, inversion-symmetric sequence.

**Standard practice.** A period over more than one cycle and a zeroed field would be expected (P-3, P-14).

**Defence.** The field scale, loop area and device-1 weakness are open, but the paper states the Φ0/2 versus Φ0 mismatch (Sec. IV, p. 6) and the claim asserts no scale. Those points are judged under D-03, D-07 and D-08.

**Strongest reading.** As written, read qualitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, Sec. IV
- **Summary:** The cyclic, inversion-symmetric shape sequence matches a loop-flux phase constraint; the quantitative field scale is judged under D-03 and D-07.

### D-07: Model sufficiency

**Claim (verbatim).** "and provide a simple model sufficient to explain the observed effect." (Abstract)

**Internal evidence.** Shapes: reproduced qualitatively (Fig. 5 vs Fig. 4). Field: model maximum at Φ0/2, assigned by the paper's area to 400 µT, data at 800 µT (D-03). Inputs: Table S1 gives Ic,A = 650 nA for device 2, but Fig. S6(b–e) show junction A switching near 1.2 µA (Table S1 lists 1300 nA for B, so the labels may be permuted); how Ic, R and Aeff were chosen is not stated. Device 1: non-convex regime predicted, not observed.

**Literature.** The solver is that of [36] (C-006).

**Alternatives.** Other models (non-pairwise coupling, extended junctions) are not compared; the paper says it neither requires nor excludes minor three-terminal terms.

**Standard practice.** State parameter provenance and a sensitivity test (P-13).

**Defence.** The paper calls the reproduction qualitative (Sec. VI), states the field mismatch (Sec. IV, p. 6) and device 1's missing non-convexity. The abstract's 'sufficient to explain' carries none of these limits.

**Strongest reading.** A pairwise RCSJ network with a loop phase reproduces the qualitative evolution of the contour in device 2 versus Φtri/Φ0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, S4–S6, Table S1
- **Would settle it:** Show simulation with measured Ic values against field, with a stated area determined independently.
- **Summary:** The model reproduces the shapes, not the field scale, and its listed device-2 junction A current does not match the measured one.

### D-08: Device 1 and model

**Check.** Fig. S4 versus S5: predicted near-collapse and concave shape at half flux are absent, which the paper states. 'Largely' is generous.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S4, S5
- **Would settle it:** Quantitative overlay of measured and simulated contours.
- **Summary:** Device 1 shows the elongated-to-narrow sequence but far weaker deformation and no non-convex regime.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
