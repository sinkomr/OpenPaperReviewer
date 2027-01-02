# Phase 3: Group C, Spectroscopy and height contrast

### C-01: Pristine spectrum

**Claim (verbatim).** "The unperturbed surface exhibits a pronounced edge at −450 meV, a broad peak near 550 meV, and multiple kinks between −100 meV and 150 meV corresponding to the conduction and valence band extrema. These LDOS features are in agreement with previous studies." (Sec. III.B, p. 3)

**Internal evidence.** Fig. 2c shows the edge near −440 meV and a peak nearer 600 than 550 meV. Between −100 and 150 meV the curve is near zero and no kinks can be made out at this scale.

**Literature.** Zhang et al., Fig. 1d [C-008], show a shoulder near −0.45 V and a peak near 0.6 V. Li et al. [C-007] show low-bias spectra without these two features in their window of −0.2 to 0.4 V.

**Alternatives.** None relevant.

**Standard practice.** A narrow-range spectrum is needed for the kinks.

**Strongest reading.** The two large features reproduce published ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-008
- **Would settle it:** A low-bias spectrum with the kinks marked.
- **Summary:** Edge and peak agree with published spectra; the kinks and their band-edge assignment cannot be seen.

### C-02: Depletion and enhancement

**Claim (verbatim).** "The strongest LDOS depletion occurs near −450 meV, while spectral weight is enhanced near the band extrema and the predicted Weyl points." (Sec. III.B, p. 3)

**Internal evidence.** Fig. 2d: −14 pS near −430 meV, where the pristine value is about 22 pS or more; about +1.3 pS near +100 meV.

**Literature.** Kohsaka et al. [C-010] write the tunnel current as a tip-height-dependent factor times the integrated LDOS, and note that this factor enters dI/dV maps.

**Alternatives.** The setpoint at 1 V, 2 nA fixes the tip height from the LDOS integrated over 0 to 1 V. The patterned spectra lose the 0.6 eV peak, so the height, and hence the overall scale of g, can differ between the two regions. A factor of 2 depletion survives this; a difference of about 1 pS may not.

**Standard practice.** P-12 is not addressed in the paper.

**Strongest reading.** The patterned area has a strong depletion near −0.43 eV and a loss of the 0.6 eV peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-010
- **Would settle it:** Spectra at a common tip height, or (dI/dV)/(I/V), for patterned and pristine sites.
- **Summary:** The depletion is large and robust; the ~1 pS enhancements are within what the tip-height setpoint could shift.

### C-03: Segments

**Check.** Fig. 2e shows the three depletions, strongest in the widest. The segments are themselves defined by an LDOS threshold (App. D), but they coincide with the topographic patches of Fig. 2b. Three segments are a thin basis for a size trend, which the sentence states only descriptively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2e
- **Summary:** The difference map shows it for the three segments.

### C-04: Broad halo is electronic

**Claim (verbatim).** "The latter coincides with enhanced LDOS between 0 meV and 300 meV, as visible in Fig. 2(e), implying an electronic rather than structural origin." (Sec. III.B, p. 3)

**Internal evidence.** Topography at 300 mV integrates g from 0 to 300 meV. (Estimate) If the integral rises by about 30 %, the height rises by ln(1.3)/(2κ) ≈ 12 pm, the order of the halo in Fig. 1e.

**Literature.** None needed.

**Alternatives.** A gentle lattice bulge would give height that does not depend on bias.

**Standard practice.** Bias-dependent imaging is the usual discriminator (P-5).

**Strongest reading.** Electronic contrast probably contributes to the halo.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2e
- **Would settle it:** Topographs of the same patch at both bias signs and several magnitudes.
- **Summary:** An electronic contribution of about the right size is plausible; a structural part is not excluded.

### C-05: Corrugation is structural

**Claim (verbatim).** "In contrast, the short-range corrugation lacks a corresponding LDOS modulation, indicating that it arises from atomic out-of-plane displacements." (Sec. III.B, p. 3)

**Internal evidence.** The argument is by elimination from Fig. 2e, a single line crossing the rows obliquely with a colour scale spanning 20 pS. No profile of g at atomic resolution, and no unit-cell-resolved g map, is shown.

**Literature.** Li et al. [C-007] find unit-cell-scale modulation of dI/dV on pristine WTe2 within −0.2 to 0.4 V, so such modulation exists in the range that sets the 300 mV image.

**Alternatives.** A change of the local electronic structure of the two Te rows (orbital weight or energy) changes their apparent height without motion. (Calculation) With κ = 11 nm⁻¹, 19 to 25 pm needs the 0 to 300 meV integrated LDOS to differ by a factor exp(2κΔz) ≈ 1.5 to 1.7 between sites; where g is 1 to 5 pS (Fig. 2c), that is a few pS at most, hard to see on the 20 pS scale.

**Standard practice.** Structural assignment from STM height normally uses bias dependence, which is not shown (P-5).

**Strongest reading.** The patterned area has larger Te-row corrugation in constant-current images.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Sec. III.B; C-007
- **Would settle it:** Bias-dependent topographs (both signs, several energies): a structural height change persists, an electronic one changes.
- **Summary:** Absence of a visible modulation in a setpoint-stabilised line cut does not show that the corrugation is atomic motion.

### C-06: Unit-cell LDOS

**Claim (verbatim).** "For comparison, LDOS variations on the unit-cell length scale can in principle occur, but are only pronounced below −400 meV." (Sec. III.B, p. 3)

**Internal evidence.** Horizontal stripes in Fig. 2e are clearest at the most negative energies.

**Literature.** Li et al. [C-007] report atomic-period modulation of dI/dV in line spectra on filled and empty states (their Fig. 4, setpoint 50 mV); below −0.4 eV their maps show unidirectional stripes only.

**Alternatives.** Line spectroscopy taken at a 1 V setpoint is a poor probe of small periodic contrast.

**Standard practice.** No quantitative amplitude against energy is given.

**Strongest reading.** In this data set the strongest visible stripes are below −400 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-007
- **Would settle it:** A unit-cell-resolved g map from −0.3 to 0.4 V.
- **Summary:** Stripes are strongest below −400 meV in Fig. 2e; published data show unit-cell modulation near the Fermi level too.

### C-07: LDOS changes

**Claim (verbatim).** "accompanied by changes to the local density of states" (Abstract)

**Internal evidence.** Fig. 2c-e show differences of up to 14 pS on a signal of tens of pS, at all three patterned segments and not in the pristine segment.

**Literature.** Consistent with no cited result to the contrary.

**Alternatives.** The setpoint effect (C-02) changes magnitudes, not the presence of a change in spectral shape.

**Standard practice.** No repeat on a second line or tip is shown; not needed for the qualitative claim.

**Strongest reading.** The patterns have a different tunnelling spectrum.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c-e
- **Summary:** The depletion near −0.43 eV and loss of the 0.6 eV peak are large.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
