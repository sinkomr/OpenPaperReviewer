# Phase 3, Group C: Valence band, resonant PES and Udd

### C-01: Co 3d resonance of the 0.8 eV peak

**Check.** The 0.8 eV peak grows towards the L3 maximum (g) and again near the L2 maximum (t) in Fig. 5c. This identifies Co 3d weight there; it does not show that all Co 3d weight is there (see C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Enhancement at both Co edges is visible in Fig. 5c.

### C-02: Resonant Raman to Auger crossover

**Check.** In Fig. 5d the kinetic energy tracks hν below the L3 edge (binding energy about 4.7 eV) and stays at 772.7 eV above it, as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5d shows constant binding energy below threshold and constant kinetic energy above.

### C-03: Te 5p weight reaching EF

**Check.** The 6.5 keV spectrum has a Fermi edge, Te 5p is favoured there by the quoted cross-section ratio, and ref 21 finds mainly Te 5p character at the near-EF crossings [C-001]. The edge fit alone would not identify orbital character; the three together do.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cross-section argument plus agreement with ARPES/DFT in ref 21.

### C-04: Weak Co 3d weight at EF

**Check.** Normalized at 0.8 eV, both soft x-ray spectra are at roughly a tenth to a sixth of the peak height at EF while the 6.5 keV spectrum is near half (read from Fig. 7a, ±0.05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 3d-weighted spectra are low, not zero, at EF.

### C-05: Udd = 3.0 eV

**Claim (verbatim).** "We obtain a value of Udd = 3.0 eV, indicating that CoTe2 is a moderately correlated material." (abstract; §III.C, Fig. 7b)

**Internal evidence.** Fig. 7b: two-hole peak (≈4.5 eV) minus self-convoluted 3d peak (≈1.5 eV). The figure labels it 3.0 ± 0.5 eV; abstract and text give no uncertainty, and none of its parts is explained.

**Literature.** The Cini-Sawatzky model in its original form assumes a closed valence shell; releasing this needs a three-hole treatment [C-003]. Ref 26 is the method paper (record checked, not read).

**Alternatives.** (1) The integral background in Fig. 7b removes everything above about 1.3 eV and so assumes no Co 3d weight in the 2–7 eV region, although the cluster model itself has strong Co–Te mixing. Any 3d weight there would raise the centroid of the self-convolution and lower U; the size is not estimated. (2) Calculation from the paper’s own numbers: above threshold, U = E_B(Co 2p3/2) − KE(L3VV) − 2E_B(3d) = 777.9 − 772.7 − 2×0.75 = 3.7 eV (3.9 eV with the HAXPES 778.06 eV), reading uncertainty about ±0.4 eV. The satellite sits about 1.2 eV deeper above threshold than at hν = 777.15 eV, and the paper uses only the latter. The relative photon-energy and binding-energy scales of the two measurements are not documented, which limits this check.

**Standard practice.** State the uncertainty and its parts (P-14), vary the background (P-13), discuss the open shell (P-18) and compare with the Auger kinetic energy (P-19).

**Strongest reading.** The two-hole satellite lies about 3 eV (with the analysis chosen) above the uncorrelated two-hole peak; a hole-hole interaction of a few eV, plausibly 2.5–4 eV, smaller than CoO literature values of 5–7 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b, Fig. 5d, Table III; C-003
- **Would settle it:** U recomputed with a Co 3d PDOS that includes the bonding region (for example on/off-resonance difference) and compared with the normal-Auger value on a common energy scale.
- **Summary:** A 3 eV-scale estimate; it depends on the background cut, on using a closed-shell method for a d7 shell and on which two-hole feature is used.

### C-06: Moderate correlation

**Check.** Any value in the range discussed under C-05 is below the 5–7 eV of the CoO analyses in SM Table I and above the 1–2 eV the paper quotes for 4d/5d compounds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds for any U in the plausible 2.5–4 eV range, below CoO values.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
