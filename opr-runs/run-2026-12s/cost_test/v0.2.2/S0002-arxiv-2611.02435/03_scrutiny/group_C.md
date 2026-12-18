# Group C: Implementation of loss and its strength

### C-01: Couplings stay fixed while resistors are added

**Check.** The lambda = 10 board was measured "without intentional resistive grounding" and the resistors were then connected (pp. 3-4); Fig. 4b (no resistors) and Fig. 4d (R = 6.61 mohm) are the same board, so the capacitive and inductive network is the same. The resistors add pads and traces, and the grounding network is changed again between 4d (6.61 mohm) and 4c (100 mohm); the paper does not say whether the same board was used for 4c. The statement is a design claim and holds at this level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The same board is measured before and after adding the resistors, so the reactive network is unchanged.

### C-02: Nominal f_c and gamma_bar, "well above gamma_bar_c"

**Claim (verbatim).** "The nominal components give fc ≃ 1.027 MHz and γ̄ ≈ 2.3 × 103 , well above γ̄c ." (p. 4)

**Internal evidence.** Recomputed: omega_c = [(2 C1 + C2) L1]^(-1/2) = [(120 nF)(200 nH)]^(-1/2) = 6.455e6 rad/s, f_c = 1.0273 MHz (agrees). gamma_bar = 1/(omega_c R C1) = 1/(6.455e6 x 6.61e-3 x 1e-8) = 2.34e3 (agrees with 2.3e3; at f_ref = 1.05 MHz 2.29e3, so "gives the same loss to two significant figures" holds). For R = 100 mohm: 155 (152 at f_ref), agrees with 1.5e2. These are arithmetic on nominal values; the paper states they are "component-based estimates rather than direct loss measurements" (p. 4), with the "measured mean resistance R = 6.61 mΩ" given without spread or method.

A cross-check against the paper's own ratios (calculation, assumptions stated). A passive network with a resistor R from node i to ground has |Z_i| <= R, since the real part of the admittance seen at i is at least 1/R. In the maps, 64 nodes (sublattices b, c, f, g) form the dark clusters, the 4 corners are ungrounded, 60 other nodes are ungrounded. The text quotes, for the same maps, corner-to-all-noncorner ratios 2.677 (c) and 7.671 (d) and corner-to-ungrounded-noncorner ratios 1.452 and 3.870. Writing a for the mean over the 60 ungrounded noncorner nodes and g for the mean over the 64 grounded nodes, ratio_all/ratio_ungrounded = a/[(60 a + 64 g)/124]. This gives g/a = 0.113 for (c) and 0.040 for (d). With the corner means read from the maps (~8 +/- 1 ohm in (c), ~40 +/- 5 ohm in (d)) a = corner/ratio_ungrounded = 5.5 and 10.3 ohm, so g ~ 0.6 ohm (c) and ~ 0.41 ohm (d). The bound requires g <= 0.10 ohm and <= 0.0066 ohm. The implied values are about 6 times and 60 times the bound. Phase 7 cross-check: a pixel-by-pixel colour read of the maps reproduces the stated node counts and ratio definitions (corner/ungrounded 1.45 (c), 4.05 (d); corner/all 2.74 (c), 8.34 (d), against the quoted 1.452, 3.870, 2.677, 7.671), and in (c) reads the 64 grounded nodes directly at 0.2-1.2 ohm (mean ~0.5) against the bound 0.10 ohm; in (d) the 0-60 colour scale cannot resolve below ~0.2 ohm. The (d) figure rests on the ratios alone and is sensitive: reaching the bound requires all-noncorner ratios of 2.95 (c) and 7.99 (d), 10% and 4% above those quoted. Sensitivity: g/a depends only on the quoted ratios and the node counts; g scales with the corner-mean reading (+/- 15% in c, +/- 12% in d), which cannot close a factor of 6 to 60.

**Literature.** The paper cites no source for the measurement of mohm-scale resistances or for the LCR meter floor.

**Alternatives.** (i) A measurement offset (lead, contact or fixture resistance of order 0.4-0.7 ohm in series with the probed node) added to every |Z_i|, which would leave the loss unchanged but means the smallest impedances in the maps are an offset, not circuit values; (ii) an effective grounding resistance of order 0.4-0.7 ohm per node (trace, pad and contact resistance, or the actual resistor), which would give gamma_bar_eff = 1/(omega_c R_eff C1) ~ 25-38 instead of 2.3e3, that is, at or just above gamma_bar_c = 19.8 and at or below the simulated corner threshold (~30 at lambda = 10, Fig. 1b); (iii) a different meaning of the ratios than assumed (for example a different set of nodes in "noncorner nodes without intentional grounding loss"). Nothing in the main text decides between these.

**Standard practice.** An effective on-site loss should be measured, or the measurement floor stated, when the resistors are of mohm scale, comparable to the 10 mohm series resistance the paper puts into LTspice and to typical trace and contact resistances (P-3, P-5, P-25). The Hermitian reference (4b) gives no information on this.

**Strongest reading.** The nominal estimates are correctly computed: f_c = 1.027 MHz, gamma_bar = 2.3e3 (R = 6.61 mohm) and 1.5e2 (R = 100 mohm). That the circuit is well above the threshold of 19.8 is not established by measurement, and the paper's own ratios imply a grounded-node impedance above the physical upper bound.

**Defence check (Phase 7).** The authors state on p. 4 that these "are component-based estimates rather than direct loss measurements", and a limitation the paper states is at most Minor unless its conclusions ignore it. They do: p. 5 says "Both lie above γ̄c in the predicted quadrupole regime" and the Fig. 4 caption repeats it, with no qualifier. Severity stays Major.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 5-6 (ratios 2.677, 7.671, 1.452, 3.870), Fig. 4c, 4d; calculation above
- **Would settle it:** a four-terminal measurement of the actual resistance from the grounded nodes to ground on the finished board, with the LCR-meter offset (measured |Z| of a node tied directly to ground), and a sweep of R across gamma_bar_c.
- **Summary:** The nominal gamma_bar is arithmetically right, but the paper's own corner ratios imply grounded-node impedances 6 to 60 times the bound R, so the real loss strength and its margin over the threshold are not established.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
