# Phase 3: group A, pipeline and experimental methods

### A-01: Phase to displacement relation

**Claim (verbatim).** "The corresponding projected displacement field is therefore obtained from the phase of the complex sample density as: ug (r) ≡ g · u(r) = φ (r)/2π" (p.4-5, Eqs. 1-3)

**Internal evidence.** Eq. 1 uses exp(-2πi q·r). With that convention, demodulating the density at g gives a phase of -2π g·u, while Eq. 2 writes +2πi g·u. Units: g = 1/d (p.4), so g·u is dimensionless; a displacement in Å along g is φ/(2π|g|), not g·u (Fig. 3 plots u111 in Å).

**Literature.** Carnis et al. state that under the negative FFT convention of Python-based codes the retrieved phase has the opposite sign to the displacement and must be negated [C-001].

**Alternatives.** The code may apply the negation and the 1/|g| factor although the equations omit them; Fig. 3 shows the iFT and atomic-position fields agreeing in sign, which supports that for the simulations.

**Standard practice.** State the sign convention and the factor (P-8) (checklist P-8).

**Strongest reading.** The simulated fields are probably computed correctly (Fig. 3); the equations as written are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 1-3; C-001
- **Would settle it:** The line of code that converts phase to displacement, for simulated and measured data.
- **Summary:** The sign conflicts with Eq. 1, and g·u is a dimensionless cycle count, not a length.

### A-02: iFT and atomic fields agree

**Check.** Fig. 3a/b and c/d show the same pattern and range. No difference map is given, and the text cites Fig. 3b (a displacement panel) for strain maxima, where Fig. 3d is meant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The two sets of maps are visibly alike.

### A-03: Why OVITO maxima are higher

**Claim (verbatim).** "This difference is consistent with the smaller spatial averaging length used in the atomistic analysis." (p.5)

**Internal evidence.** A sphere of radius 10 Å has diameter 20 Å and volume (4π/3)(10 Å)^3 = 4189 Å^3; a cubic voxel of 12.76 Å has volume 2078 Å^3. The atomistic averaging region is about twice the voxel, not smaller.

**Literature.** No outside source needed.

**Alternatives.** Truncation of reciprocal space in the iFT (ringing and extra smoothing beyond one voxel) could lower the iFT maxima; a weighted average in OVITO could also act shorter than its radius. Neither is described.

**Standard practice.** State the averaging kernel of both routes (checklist P-4, P-6).

**Strongest reading.** The two routes give similar maps; the reason for the difference in maxima is not the one given.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; Fig. 3 caption
- **Would settle it:** Atomistic fields averaged on the same 12.76 Å cubic voxels, subtracted from the iFT fields.
- **Summary:** A 10 Å averaging radius spans 20 Å, larger than the 12.76 Å voxel.

### A-04: Voxel-averaged strain definition

**Check.** A finite-difference of a voxel-sampled field is an average over the sampling interval; Fig. 6 shows the effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.5; Fig. 6
- **Summary:** Follows from sampling and is illustrated by Fig. 6.

### A-05: Non-equilibrium shape inferred from ratios

**Claim (verbatim).** "Note that the ratios used for the twinned Au and Pt NCs differ from the theoretical surface energies of Pt31–33 , implying that the nanocrystals did not reach their thermodynamic equilibrium shape." (p.2)

**Internal evidence.** No ratio used for either particle is printed. The sentence compares the Au particle's ratios with Pt surface energies.

**Literature.** Ref. 33 reports grain-boundary properties, not surface energies [C-012].

**Alternatives.** Ratios measured in air at 1100 °C may differ from 0 K vacuum calculations because of adsorption, temperature or the support, without the shape being out of equilibrium.

**Standard practice.** Report the ratios and compare each metal with its own values (checklist P-6).

**Strongest reading.** The shapes used differ from those predicted by 0 K surface energies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2; C-012
- **Would settle it:** A table of the facet-distance ratios and the reference energies.
- **Summary:** The ratios are not reported, Au is compared with Pt energies, and ref. 33 is about grain boundaries.

### A-06: Origin of the Au nanocrystals

**Claim (verbatim).** "Finally, Au nanocrystals were also prepared by dewetting a 20-nm thin Pt film on an ‘epi-ready’ c-plane oriented sapphire substrate." (p.15, Methods)

**Internal evidence.** The same paragraph says the film was heated "above the gold melting point, resulting in liquid-state dewetting", so "Pt film" is evidently meant to read "Au film". The heating rate "50◦ C" also lacks a time unit.

**Literature.** Not needed.

**Alternatives.** A typographical slip is the ordinary reading.

**Standard practice.** Correct the sample description (checklist P-6).

**Strongest reading.** The Au crystals were made by dewetting a thin film on sapphire.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p.15
- **Would settle it:** Corrected text.
- **Summary:** Gold crystals cannot come from a platinum film; the next sentence refers to the gold melting point.

### A-07: Rocking scan of the Pt particles

**Claim (verbatim).** "We measured the 111 Pt Bragg reflection in three-dimensions by rotating the particle around the Bragg angle (20◦ ) through 3◦ , in steps of 0.012◦ ." (p.15, Methods)

**Internal evidence.** The methods paragraph covers both dewetted Pt particles with one scan setting.

**Literature.** The earlier paper on the same two particles states 3° with 0.012° steps for NP300 and 2° with 0.005° steps for NP650, at 450 °C in a gas-flow cell [C-002].

**Alternatives.** NC650 could have been re-measured for this paper; the text does not say so, and Figs. 5a/10a are labelled Ar atmosphere as in the earlier work.

**Standard practice.** Give the scan, temperature and resolution of each data set shown (checklist P-6).

**Strongest reading.** The setting is right for NC300.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.15; C-002
- **Would settle it:** The scan parameters of the NC650 data set plotted in Figs. 5a, 7a and 10a.
- **Summary:** The source of these data gives 3° in 0.012° steps for NC300 only; NC650 used 2° in 0.005° steps.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
