# Group D: Bi2Te3/FeTe and moiré engineering

### D-01: Bi moiré period

**Check.** Moiré peaks in the NJ map at (12,−17) and (18,−9) imply a long period of about 3.0 nm (±0.5 nm) [C-013]; 8a3 = 3.5 nm, or 8 atomic rows = 3.0 nm. A later study reports 7×√3 for this system [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-013; C-011
- **Summary:** Deposited map peaks give a long period near 3.0 nm, consistent with 8a3 within pixel resolution.

### D-02: Bi gap closes near 12 K

**Check.** Extended Data Fig. 6a (1 K steps to 13 K) shows the gap vanishing at 12 K. Refs. 44, 45 report transitions near 12 K [C-005], [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 6a; C-005; C-006
- **Summary:** The temperature series shows the gap filling in and gone by 12 K, as reported transport Tc suggests.

### D-03: Two gaps and multiband superconductivity

**Claim (verbatim).** "The superconducting gaps observed in these bilayers exhibit a two-gap feature, indicating multiband superconductivity in FeTe-based heterostructures43-47." (Discussion, p. 10)

**Internal evidence.** Sb2Te3 spectra show two features and fit with two s-wave gaps. For Bi2Te3 the second gap appears only after averaging spectra with strong QPI structure.

**Literature.** No two-gap or multiband statement was found in the preprints of refs. 43-46 [C-004], [C-005], [C-006], [C-012]; ref. 47 was not opened.

**Alternatives.** One anisotropic gap, or QPI/bound-state features outside a single gap, can mimic a second gap.

**Standard practice.** Fit comparison of one anisotropic against two isotropic gaps (P-1).

**Strongest reading.** The spectra are consistent with two gaps in these bilayers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Extended Data Fig. 7a; C-004; C-005; C-006; C-012
- **Would settle it:** A model comparison with uncertainties.
- **Summary:** Two features are seen here; the cited works opened do not report multiband gaps, and the Bi2Te3 outer feature needs averaging against QPI.

### D-04: Bi coherence-peak map modulation

**Claim (verbatim).** "reveals that the amplitude of the convoluted coherence peak exhibits enhanced spatial modulation that conforms to the moiré superlattice" (p. 9; Extended Data Fig. 7d,e)

**Internal evidence.** In the deposited map the moiré-vector peaks are about 0.35-0.4% of the mean, comparable with Bragg and QPI components.

**Literature.** None needed.

**Alternatives.** Setpoint coupling gives the same periodicity.

**Standard practice.** A quantified comparison with a reference bias (P-5).

**Strongest reading.** The coherence-peak amplitude carries a weak moiré-periodic component.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 7d-g; C-013
- **Would settle it:** Amplitude at Q versus bias, normalized to a common setpoint.
- **Summary:** Moiré peaks exist but are about 0.4% of the mean, and nothing defines what they are enhanced relative to.

### D-05: Bi Josephson map periodicity

**Claim (verbatim).** "The FT of NJ(r) (Fig. 4f) closely matches that of the atomic resolution STM image (Fig. 4b), confirming that the CPDM states share the same periodicity as the moiré superlattice." (p. 9)

**Internal evidence.** From the deposited NJ map [C-013], amplitude relative to the mean: moiré vectors 1.2% and 1.0%; the three Bragg vectors 10.9%, 3.8% and 3.6%; median background 0.08%. So the moiré peaks are real (about 12-15 times background). Fig. 4g keeps only the moiré vectors, which hides the size of what was removed. The map correlates with gJ × RN² by construction (r = 0.999).

The authors could reply that the claim concerns periodicity only, and the moiré peaks are there and are absent from the RN map's leading components. The periodicity of that weak component holds; that the map's modulation is mainly a moiré-periodic pair density does not.

**Literature.** None needed.

**Alternatives.** A 1% moiré component can arise from setpoint or topographic coupling; Bragg-periodic contrast shows the junction is site-sensitive at the 10% level.

**Standard practice.** Quote the amplitudes and show setpoint independence (P-4, P-5).

**Strongest reading.** The Bi2Te3 zero-bias map contains a weak (~1%) moiré-periodic component.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,f; C-013
- **Would settle it:** Maps at several junction resistances, with the moiré amplitude against RN.
- **Summary:** Moiré peaks are present but only about 1% in amplitude; lattice Bragg peaks of 4-11% dominate the map.

### D-06: Substitution changes the period

**Claim (verbatim).** "By substituting Sb2Te3 with Bi2Te3, we achieve control over both the periodicity" (Abstract)

**Internal evidence.** Short period 0.74 to 0.76 nm (3%); long period about 4.8 to 3.0-3.5 nm, from the deposited maps and the stated cells.

**Literature.** A later study also finds a shorter period for Bi2Te3 [C-011].

**Alternatives.** Growth-dependent strain or orientation; one region per composition is shown.

**Standard practice.** Reproducibility across islands and growths (P-10); optional.

**Strongest reading.** Swapping the chalcogenide changes the period between two discrete values.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, 4b; C-013
- **Summary:** The two compositions show different moiré periods, mainly along the long axis.

### D-07: Substitution changes the magnitude

**Claim (verbatim).** "we achieve control over both the periodicity and magnitude of the CPDM states." (Abstract; Fig. 4i)

**Internal evidence.** Fig. 4i compares smoothed, normalized traces: about ±68% (Sb) and ±18% (Bi), with an x axis that has no label. The smoothing is not described. The Sb and Bi data differ in Doffset (40 against 125 pm), setpoint current (4 against 2 nA), and RN (0.92 against 0.28 MΩ), and probably tip. The Bi linecut (Fig. 4h) oscillates by 15.5% at 0.756 nm and 4% at 0.38 nm (first harmonics). Along the minor diagonal, Bragg vectors of 10.9% and 3.8% in the Bi map project onto the same period as Q1 and Q2 (1.2% and 1.0%), and the Q1+Q2 Bragg vector (3.6%) gives 0.38 nm. The Bi linecut therefore matches mostly lattice contrast. The Sb cut has the same degeneracy and no map to separate them.

**Literature.** None needed.

**Alternatives.** Junction-condition, tip or area differences; electronic differences between Sb2Te3 and Bi2Te3 other than the period.

**Standard practice.** Same tip and junction conditions, 2D maps for both, uncertainty on the amplitude (P-4, P-6, P-10).

**Strongest reading.** On one linecut each, the relative zero-bias modulation is smaller for Bi2Te3; control of magnitude by the moiré is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4h,i; C-013
- **Would settle it:** 2D NJ maps of both compositions under matched RN, reporting amplitude at Q.
- **Summary:** The compared linecuts differ in junction conditions, and along them lattice and moiré periods coincide; the Bi2Te3 map indicates its linecut is mostly lattice contrast.

### D-08: Programmable tuning by Bi/Sb ratio

**Claim (verbatim).** "By tuning the Bi/Sb ratio, the lattice constant of the (Bi,Sb)2Te3 layer can be adjusted43-45, thereby allowing programmable moiré superlattice potential" (p. 8)

**Internal evidence.** No alloy sample is measured.

**Literature.** Ref. 44 studies (Bi1−xSbx)2Te3/FeTe across x and relates it to lattice mismatch [C-005].

**Alternatives.** Alloying also changes carrier density and disorder.

**Standard practice.** One intermediate composition.

**Strongest reading.** Two compositions give two moiré cells; continuous programmability is a proposal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-005
- **Would settle it:** STM on intermediate x.
- **Summary:** Lattice tuning by alloying is reported; only the two end compositions are measured here, and no intermediate moiré is shown.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
