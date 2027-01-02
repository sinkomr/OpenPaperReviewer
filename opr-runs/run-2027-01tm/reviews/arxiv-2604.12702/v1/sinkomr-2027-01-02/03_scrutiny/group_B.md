# Group B: Field sweeps and thickness dependence

### B-01: D1 reversible

**Check.** The drawn paths of Fig. 1c contain one Rxx curve and one Rxy curve for D1, each spanning -12 to +12 T in one pass; D2-D4 have two branches. Reversibility of D1 is therefore not shown there. Fig. 2a puts the area near zero at 43 nm, without the curves (P-3).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** Both D1 sweep directions overlaid, with their difference.
- **Summary:** Fig. 1c draws only one sweep per channel for D1.

### B-02: Linear MR of D1 and its origin

**Claim (verbatim).** "Rxx of D1 shows surface-dominated linear MR (LMR) followed by two characteristic fields, Bc1 and Bc2" (p. 2)

**Internal evidence.** Fig. 1c shows roughly linear positive MR at high field in D1, with small spikes near 3 T. The labels Bc1 and Bc2 are drawn with no stated definition. No data separate surface from bulk conduction.

**Literature.** Lei et al. report linear MR above Bc2 in a 120 nm flake and attribute it to surface states from its angle dependence [C-001]. Zhu et al. report linear MR above the canted-to-ferromagnetic transition near 8 T and suggest a topological (Weyl-like) mechanism, not surface states (abstract only) [C-002].

**Alternatives.** Bulk band-structure or disorder-driven linear MR would look the same at one field orientation; nothing here excludes them.

**Standard practice.** Angle or thickness scaling would be needed to call the MR surface-dominated (P-8).

**Strongest reading.** D1 shows linear high-field MR with two characteristic fields; the surface attribution is borrowed from work on another sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-001; C-002
- **Would settle it:** Angle dependence of the D1 high-field slope.
- **Summary:** Linear MR is shown; that it is surface-dominated is not.

### B-03: D4 Hall plateau

**Check.** From the drawn paths the D4 Ryx saturates at 0.500 h/e2, that is h/2e2, with Rxx near zero. This is a quantized plateau with Chern number 2, as B-04 says, not a "half-quantized" one, a term normally meaning half of e2/h in conductance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** Replace "half-quantized" with "quantized at h/2e2".
- **Summary:** The plateau is h/2e2 (C = 2), not half-quantized.

### B-04: C = 2 Chern insulator

**Check.** Ryx = h/2e2 with vanishing Rxx is what Ge et al. describe as a Chern insulator with two chiral edge states [C-003]. Liu et al., co-cited, report C = 1 and C = 0 states, not two edge states [C-004]; [32] carries the citation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c D4 matches the reported C = 2 signature.

### B-05: Non-monotonic thickness dependence

**Claim (verbatim).** "The hysteresis reaches a pronounced maximum at a thickness of 17–18 nm (D3) and is subsequently suppressed again as the thickness is further reduced to ∼ 13 nm (D4)." (Abstract; p. 2; Fig. 2a; p. 5)

**Internal evidence.** Fig. 2a shows a peak of about 380 Ohm.T at 17-18 nm, about 65 at 20 nm and 120 at 13 nm. Fig. 1c gives the Rxx branches of D2, D3, D4 in h/e2, so the same integral can be done. From the drawn paths, integral of |Rxx(branch 1) - Rxx(branch 2)| dB over ±11.9 T is 5.6 Ohm.T (D2, 20 nm), 2.36x10^3 (D3, 17 nm) and 2.60x10^4 (D4, 13 nm). D4 is 11 times D3, not 0.3 times. Without any integration: the largest branch separation is 4 Ohm, 475 Ohm and 3.9 kOhm. Dividing by the mean resistance (3.6, 5.9, 14.5 kOhm) gives 0.0016, 0.40 and 1.8 T: still monotonic. Restricting to |B| < 3 T gives 3, 1.4x10^3 and 9.9x10^3 Ohm.T. One other measure gives a different order: dividing each area by that device's own field-induced change (max minus min of the two branches: 5 Ohm, 1.38 kOhm, 29.8 kOhm) gives 1.1, 1.7 and 0.87 T, highest in D3. The paper neither states nor uses such a normalization; its A is an unnormalized integral in Ohm.T (p. 2), and 1.1 : 1.7 : 0.87 is not the ratio 65 : 380 : 120 of Fig. 2a.

**Literature.** Yang et al. find that hysteresis and coercive fields in few-layer MnBi2Te4 depend on thickness and on odd or even layer number [C-008]; the paper does not discuss either.

**Alternatives.** Part of the D4 difference at 5-8 T is a shift of about 0.3 T between branches, possibly sweep lag; removing |B| > 3 T leaves D4 about 7 times D3. Resistivity rather than resistance, if that is what Fig. 2a used, would need a per-device geometry factor that is not given and that would have to differ by about 2500 between D2 and D4 to reconcile the ratios.

**Standard practice.** One device per thickness, no repeats, no normalization across geometries (P-9, P-13).

**Strongest reading.** In absolute area, and per unit device resistance, the Fig. 1c hysteresis grows monotonically from 20 to 13 nm. Relative to each device's own field-induced resistance change it is largest in D3, by less than a factor of two (three flakes, one each); the claim as written, for the area the paper defines, does not hold.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c against Fig. 2a
- **Would settle it:** Raw up and down Rxx of all 14 devices and the script that produced Fig. 2a, with the normalization stated.
- **Summary:** For the area the paper defines, its own Fig. 1c curves give the largest hysteresis at 13 nm, not at 17 nm.

### B-06: Hysteresis areas of Fig. 2a

**Claim (verbatim).** "the total hysteresis area (A) extracted from Rxx , is plotted as a function of thickness." (p. 2; Fig. 2a)

**Internal evidence.** The text defines A as the integral of the absolute up-down difference of symmetrized Rxx. Applied to Fig. 1c this gives 5.6, 2.36x10^3 and 2.60x10^4 Ohm.T where Fig. 2a shows about 65, 380 and 120: factors of 0.09, 6 and 220, so no common unit or geometry factor reconciles them. Fig. 2a has 14 thicknesses; only four devices are described. Fig. 3c gives 381 Ohm.T for D3 at 0 degrees, agreeing with Fig. 2a, not with Fig. 1c. The Fig. 3a traces at 0 degrees are the same D3 loop as Fig. 1c (peak-to-peak, largest separation and area all convert at 300 Ohm per mOhm.cm), which corroborates the Fig. 1c curve.

**Literature.** No outside source applies.

**Alternatives.** Fig. 2a may come from resistivity, a narrower field window or another cooldown; the paper states none of these.

**Standard practice.** Normalization, integration window and the list of devices are needed (P-2, P-6, P-9).

**Strongest reading.** Fig. 2a plots a set of areas whose derivation from the shown data cannot be reproduced.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c; Fig. 2a; p. 2
- **Would settle it:** A table of devices with thickness, layer number, geometry, window and area.
- **Summary:** Areas computed from Fig. 1c differ from Fig. 2a by factors from 0.09 to 220.

### B-07: Rxy follows the same trend

**Check.** No Rxy area is plotted. From the Fig. 1c paths the integrated branch difference of Ryx is 2.0x10^2, 2.8x10^3 and 5.8x10^3 Ohm.T for D2, D3, D4: larger in D4 than in D3, unlike the Rxx trend of Fig. 2a. The reply available to the authors: divided by each device's own Ryx range, the areas are 0.28, 2.5 and 0.23 T, highest in D3. The paper states no such normalization and defines A as an unnormalized integral.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** An Ryx area plot for all devices.
- **Summary:** In Ohm.T, as the paper defines area, Ryx hysteresis in Fig. 1c is larger at 13 nm than at 17 nm.

### B-08: Temperature dependence

**Check.** Fig. 2b loop areas from the paths are 24, 25, 23, 19 and 6.5 (arbitrary units) at 2, 3, 5, 10, 20 K, so weakening is shown. At 25 K only one curve is drawn, so absence above TN is not shown (P-3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Both sweep directions at 25 K.
- **Summary:** Weakening is shown; the 25 K null has only one sweep.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05 (E-02, E-03, E-07, E-10)
- Registry changes made in this phase: none
