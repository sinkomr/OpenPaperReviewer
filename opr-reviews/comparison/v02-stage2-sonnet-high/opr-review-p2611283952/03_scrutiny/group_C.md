# Phase 3: Group C, powder diffraction, lattice parameters, bond lengths and octahedral rotation

### C-01: a and c evolve continuously from 375 to 15 K

**Check.** Fig. 2(c,d) and SM Table I show a and c changing smoothly with temperature (a from 5.5004 to 5.4815 A, c from 25.8036 to 25.8180 A between 375 and 15 K), with no step. SM Fig. 5 shows the volume and c/a as smooth as well. No first-order jump is visible in the data shown, which is what the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The lattice parameters in Fig. 2(c,d) and SM Table I vary smoothly, with no jump.

### C-02: A distinct c-axis anomaly at 200-240 K coinciding with TN

**Claim (verbatim).** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]." (Sec. IV.B.1)

**Internal evidence.** Fig. 2(d) shows c deviating from a smooth trend over a wide window, about 40 K. No uncertainty bars are drawn on the refined c values and no fit to a smooth background is given, so the anomaly's size relative to the refinement noise cannot be read off. The same paper reports that the volume and c/a are smooth across the transition (SM Fig. 5) and that a is smooth through TN (Fig. 2c). The text gives the anomaly a 40 K width while placing its coincidence at TN, which is set at 240-244 K in different places.

**Literature.** A powder total-scattering study reports inflection points in the temperature evolution of both a and c near the weak-ferromagnetic transition [C-012]. That supports an anomaly of this kind. Its abstract also reports local distortions and no lowering of the average symmetry [C-012]. [39] was read as an abstract only (weak ferromagnetism near 250 K) [C-013].

**Alternatives.** Refinement correlations between c and the oxygen z parameter, which produce apparent wiggles where Rwp is 14-15% and GOF is 62-66 (SM Table I), and lattice contraction from other sources. Not excluded.

**Standard practice.** A lattice anomaly claim needs error bars and a smooth baseline fit (P-3, P-22). Neither is shown.

**Strongest reading.** c departs from a smooth trend somewhere between 200 and 240 K, in line with a published inflection of the same lattice parameter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c,d), SM Fig. 5, SM Table I; C-012; C-013
- **Would settle it:** The c values with refinement uncertainties and a fitted smooth baseline.
- **Summary:** A c-axis anomaly is plausible and echoed in the literature, but its size is not shown against refinement noise.

### C-03: In-plane Ir-O1-Ir angle drops until 150 K

**Check.** Fig. 3(a) inset plots the refined in-plane Ir-O1-Ir angle, which falls below about 250 K and continues to 150 K. This is what Rietveld refinement returns, and the sense of change fits a growing rotation. The refined oxygen position underlying it has no error bars in SM Table I and is non-monotonic between 300 and 375 K (O1 x). The absolute rotation derived from it (about 8-9 deg) is below the 11.8 deg of neutron refinement [C-007], which is taken up in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The inset shows the trend; absolute values and uncertainties are treated in D-01.

### C-04: Basal Ir-O1 bond length rises below 250 K, then plateaus below 200 K

**Check.** Fig. 3(b) shows the refined Ir-O1 distance rising from about 255 K and levelling below about 200 K, and the trend is as stated. Its absolute value of 1.9645 A compares with 1.981 A in the neutron refinement [C-007], again a Rietveld offset from a different probe. The apical Ir-O2 distances scatter by about 0.01 A (SM Fig. 5c), the same order as the change in question, so the plateau is read at the noise level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The trend is what Fig. 3(b) plots; its size is close to the refinement scatter.

### C-05: The Ir-O1 thermal expansion coefficient has an absolute minimum at TN

**Check.** The coefficient in the Fig. 3(b) inset oscillates by about 2e-5 per K about zero, with minima at 210 K (about -3.5e-5) and at 240 K (about -6.7e-5). The 240 K minimum is the lowest point, as stated, but a numerical derivative of refined distances on a grid of 5-20 K amplifies refinement scatter, and the 210 K minimum has half that depth. "Precisely at TN" is a reading of one point, with no error bar, where the value of TN is itself 240-244 K across the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3(b) inset, SM Fig. 5(c)
- **Would settle it:** The derivative with uncertainties propagated from the refinement, or a smoothed fit with a confidence band.
- **Summary:** The deepest minimum is at 240 K, but the derivative oscillates by as much elsewhere and has no error bar.

### C-06: Structural levelling matches the crossover to 3D order

**Claim (verbatim).** "Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling." (Sec. IV.B.1)

**Internal evidence.** The match is a dip at about 210 K in the Fig. 3(b) inset, set against the 210 K crossover of B-10. That dip is one of several oscillations of similar size in the inset (C-05), and the Fig. 3 caption labels it T3D (225-227 K elsewhere). The crossover itself has no defined criterion (B-10). A match of two undefined or noisy features to within the 5-10 K grid is not evidence of a link.

**Literature.** Nothing cited relates a Ir-O1 derivative to interlayer coupling.

**Alternatives.** Noise in the derivative; chance coincidence of one feature with a 40 K wide anomaly window.

**Standard practice.** A structural-magnetic coincidence needs the uncertainty on each temperature and an independent measure of the structural feature (P-4, P-15, P-22). Neither is given.

**Strongest reading.** A dip in a noisy derivative lies near the 210 K drawn on the RXD figure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05, B-10
- **Basis:** paper: Fig. 3(b) inset, Fig. 2(a,b), Fig. 3 caption
- **Would settle it:** Uncertainty bands on the derivative and a defined criterion for the crossover temperature.
- **Summary:** A noisy dip near 210 K and an undefined crossover do not show a direct match.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (D-01), C-04 (C-05, D-06)
- Registry changes made in this phase: none
