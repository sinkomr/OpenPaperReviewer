# Group D: Array simulation

### D-01: 90.7% accuracy with a 10×10 array

**Claim (verbatim).** "With optimized encoding, a 10×10 SSN array achieves 90.7% accuracy for contactless magnetic trajectory recognition" (abstract)

**Internal evidence.** Fig. 5g ends at 90.7%. There is no array: Sec. 2.4 says "we simulate", Fig. 5a is a "simulated" array, and the introduction says "modeled". The PDF abstract does not say so; the arXiv listing abstract does. The inputs are written handwriting tracks turned into fields by Eq. 4 and into spikes by a measured response curve; the source height, the curve used (250 mV in Fig. 5d, 260 mV in Fig. 4), the number of seeds and a validation set are not given. "Optimized" means an encoding ratio of 20 and two junctions per input, eight times the write cycles of the base case.

**Alternatives.** The accuracy mostly measures how well an SNN classifies field maps of digit strokes, which are easy inputs; a software encoder reaches 92.1%. Device non-idealities that a real array would add (junction spread, temperature, crosstalk, write-voltage error) are absent.

**Standard practice.** Seeds with spread, validation split, writer-independent split (P-25), junction spread (P-22).

**Strongest reading.** A software simulation of 100 identical ideal Bernoulli encoders with a measured response reaches about 90.7% on one random split.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.4; Methods p. 14; Fig. 5a, 5g
- **Would settle it:** The simulation repeated with measured spread over many junctions and several seeds, with "simulated" in the abstract; a hardware array would be the full test.
- **Summary:** The figure is from an idealized software simulation, not an array.

### D-02: 87.2% with the base encoding

**Check.** Fig. 5g shows the base curve ending near 0.872-0.875. It is a simulation result, as the section states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches Fig. 5g; single run.

### D-03: 53% fewer epochs

**Claim (verbatim).** "the optimized SNN also reaches the same accuracy with approximately 53% fewer training epochs."

**Internal evidence.** The base reaches 87.2% quoted at 60 epochs; the optimized curve first touches that level near epoch 20 and stays there from about 25-28. Against 60 epochs that is 53-67%; against the base curve's own first crossing (near epoch 43) it is about 35-55%. The definition is not given, and each optimized epoch uses eight times the device cycles.

**Strongest reading.** The optimized encoding converges in markedly fewer epochs; the percentage depends on the definition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g
- **Would settle it:** The criterion for "reaches" and results over several seeds.
- **Summary:** The percentage depends on an unstated criterion.

### D-04: comparable to the software baseline

**Check.** 92.1% against 90.7% on 1,455 test samples is a 1.4-point gap, about two binomial standard errors (0.76 points each). "Comparable" describes this fairly; the baseline is called software and the SSN path is also a software model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated numbers bear out the comparison within the simulation.

### D-05: field profile of the moving source

**Claim (verbatim).** "The magnetic field of the moving source was modeled using a simplified spatial profile,[43,44] with a maximum out-of-plane magnetic field of B_max = 20 mT directly beneath the source."

**Internal evidence.** Eq. 4, h^3/(d^2+h^2)^{3/2}, is the vertical field of a point magnetic charge. Fig. 5a shows a spherical magnet. A uniformly magnetized sphere with vertical moment has the dipole field (2h^2 - d^2)h^3 / [2(d^2+h^2)^{5/2}] normalized to 1 below it, which changes sign at d = √2 h. h is not given.

**Literature.** Ref. 43 treats a high-aspect-ratio tip approximated as a monopole and separately notes dipole sources [C-012]; ref. 44 concerns screening currents in a Pb stripe [C-013]. Neither supports a monopole profile for a spherical magnet.

**Alternatives.** A long magnet with its far pole well away would give Eq. 4; the paper calls the profile simplified.

**Strongest reading.** A positive, radially decaying test profile was used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 4; Fig. 5a; C-012
- **Would settle it:** State h and either call the source monopole-like or rerun with the dipole field.
- **Summary:** The profile is a stated simplification but is not that of the sphere drawn.

### D-06: robustness to device variation

**Claim (verbatim).** "System-level validation further demonstrates accurate contactless magnetic-trajectory recognition with strong robustness to device variation."

**Internal evidence.** No result in the main text varies any device parameter; the Methods use one measured response for all 100 inputs. No supplementary item is pointed to for it.

**Alternatives.** Robustness might be expected from averaging in a trained network, but shifts of the response by a few mV of switching voltage move it by several mT (slope about 1.2 mT/mV), which is not negligible on a 0-20 mT input.

**Standard practice.** Accuracy against junction-to-junction spread taken from measurements (P-22); variation between MTJs is a recognized issue [C-008].

**Strongest reading.** None on variation; the simulation shows accuracy for identical devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, Sec. 2.5, Methods p. 14
- **Would settle it:** Measured response curves for many junctions and accuracy with that spread, with and without per-junction calibration.
- **Summary:** No variation study is reported.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
