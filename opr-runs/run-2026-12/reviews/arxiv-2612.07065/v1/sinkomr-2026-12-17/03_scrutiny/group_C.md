# Group C: Charge-order superlattice and SHG

### C-01: SHG intensity collapses within about 100 fs

**Check.** Fig. 2c (500-dpi crop): the onset is at about -0.07 ps, the intensity change is about -0.17 at 0.03 ps, -0.27 at 0.1 ps and reaches its minimum of about -0.35 at about 0.22 ps. The 10 to 90 per cent rise is about 0.15 ps; a Gaussian instrument response of 100 fs FWHM alone gives about 0.11 ps, so the intrinsic rise is of order 0.1 ps. "Within ~100 fs" (with the tilde) holds for most of the change, and in any case the drop is complete well before the lattice responds (about 3 ps and later). "Collapse" here is a drop of about 25 to 35 per cent in intensity (SI Fig. 6c plateau -0.26), that is about 13 to 19 per cent in amplitude; ref. [22] found 14 per cent for the tensor components in bulk LuFe2O4 (C-002). No rise time was fitted and no error bars are plotted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** SHG drops by most of its change within about 0.1 ps, and fully by 0.25 ps

### C-02: The superlattice reflection collapses within about 100 fs

**Internal evidence.** The timescale is obtained from a model (Methods p. 28): a background Abg[1 - exp(-t/τbg)] plus a damped cosine, convolved with a 30-fs response. The paper reports T, τ and φ but not τbg, Abg, A or the fit window. In Fig. 3a the fitted background reaches about -0.067 within about 0.1 ps, while the measured trace itself falls to its first minimum of about -0.10 at about 0.27 ps and the first residual lobe (+0.04 at 0.03 ps) is as large as the step. A faster step with a large positive lobe and a slower step with a different phase can describe the first 0.3 ps similarly; no fit with other τbg or other phase is shown (P-11, P-33). The step is about 7 to 10 per cent of the intensity (Figs. 2b, 3a), against a suppression of about 65 per cent at 1 ns (Fig. 2e): "collapse" labels the first tenth of the decay.

**Literature.** None needed.

**Alternatives.** The step is partly the oscillation's first half-cycle; the fit's separation depends on the assumed cosine phase at t0.

**Standard practice.** Report all fit parameters, with their uncertainties and the sensitivity of τbg to the model (P-9, P-11).

**Strongest reading.** The superlattice intensity falls by about 7 to 10 per cent within about 0.1 to 0.3 ps and then continues to decay; the sub-100-fs timescale of the step holds in the authors' decomposition, whose parameters are not reported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3a; Methods p. 28; p. 14
- **Would settle it:** the fitted τbg and its uncertainty, and fits with a free phase and with alternative background forms
- **Summary:** the step is fast in the authors' fit, but τbg is unreported and the step is a tenth of the full decay

### C-03: SHG "directly probes the in-plane polarization"

**Internal evidence.** The SHG measurement uses pump and probe along a, the d11 geometry (Methods p. 27); the pattern of SI Fig. 3 supports the tensor assignment (A-01). SHG intensity is proportional to the square of the second-order susceptibility, not to the polarization itself; the body text (p. 14) already limits the meaning: the collapse "reflects the partial melting of the same in-plane charge order, η, ... rather than a loss of the polarization as a whole". The abstract's wording is stronger than the body text. No reflectivity or absorption change at 1300 or 650 nm after the pump is shown for the film (P-28).

**Literature.** The same group's bulk LuFe2O4 study measured the pump-induced reflectance change at 1300 nm and found it below 3 per cent (0.5 per cent in the ac plane), too small to explain the SHG change [C-002]. Ref. [25] ties the SHG intensity to the charge-order correlation length along c [C-001].

**Alternatives.** A change of linear absorption or reflection at the probe or second-harmonic wavelength; a depth-limited signal; sensitivity to the ionic positions as well as to the charge pattern. The bulk control makes the first unlikely for the film; it was not repeated for the film.

**Standard practice.** A linear-optics control on the same film (P-28); the SHG amplitude rather than intensity when comparing with other probes (P-29).

**Strongest reading.** The in-plane (d11) SHG intensity, a measure of the in-plane second-order susceptibility tied to the polar charge order, drops by about 25 to 35 per cent within about 0.25 ps. This is evidence of a rapid reduction of the in-plane order that produces the SHG; it is not a direct measurement of the polarization vector.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Abstract p. 3; p. 14; Methods p. 27; C-002
- **Would settle it:** the pump-induced reflectivity and absorption change at 1300 and 650 nm on this film, and SHG polarization components beyond d11
- **Summary:** SHG is a measure of the susceptibility tied to in-plane order, which the body text itself says is not the whole polarization

### C-04: SHG settles into a constant plateau

**Check.** Fig. 2c: about -0.24 ± 0.02 from about 1.5 ps to 50 ps, with point-to-point scatter of the order 0.02. Before that, a dip to -0.35 at 0.22 ps and a partial recovery to about -0.25 by about 0.9 ps (see C-09). The plateau agrees with the persistent suppression described for bulk LuFe2O4 over 200 ps [C-002]. No error bars are plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** plateau of about -0.24 from 1.5 ps to 50 ps within the scatter

### C-05: The superlattice reflection keeps decaying over tens of picoseconds

**Check.** Fig. 2b (300-dpi crop): about -0.065 near 0.7 ps, -0.08 at 3 ps, -0.16 ± 0.01 at 50 ps, falling steadily; the lattice trace of Fig. 2a rises to a maximum at 15 ps and recovers by about a third. The two time courses differ in shape, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** superlattice intensity falls monotonically from 3 to 50 ps while Δq peaks and partly recovers

### C-06: Maximum suppression at about 1 ns, then slow recovery

**Check.** Fig. 2e and SI Fig. 5b: from about -0.35 at 0.1 ns to about -0.6 at 0.4 ns, a plateau at -0.6 to -0.65 (scatter ±0.03) to about 1 ns, then recovery to about -0.27 at 100 ns. "About 1 ns" is the end of the plateau; the rise is mostly complete by 0.4 ns. No time constant is fitted. SI p. 9 gives -0.65 at 1 ns. The data between 50 ps (end of the XFEL trace) and 0.1 ns are not measured in either experiment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** suppression builds to about -0.6 over 0.1-0.4 ns, plateaus to 1 ns, then recovers

### C-07: Charge-order and lattice responses are "not correlated with one another"

**Internal evidence.** Up to 50 ps the time courses differ in shape (C-05). In the synchrotron traces (Figs. 2d, 2e) both quantities reach their extremes within a factor of 2 to 5 of each other (0.2 ns and 0.4 to 1 ns) and both recover over tens of nanoseconds. No correlation analysis is shown, and a common cause (heating of the film) would produce correlated slow responses; this alternative is not excluded (Topic 3, 05_methods.md).

**Literature.** None needed.

**Alternatives.** Quasi-thermal response of both quantities at ns timescales.

**Standard practice.** A quantitative comparison, such as the superlattice intensity versus the shift parametrized by delay (P-8, P-25).

**Strongest reading.** In the first 50 ps the lattice shift and the superlattice intensity have different shapes; on the nanosecond scale they are similar in timing and the paper does not show that they are independent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 15
- **Would settle it:** a delay-parametrized plot of ΔI/I against Δq at one calibrated excitation, compared with the static temperature dependences
- **Summary:** shapes differ to 50 ps, but at 0.1-100 ns both follow a similar time course and independence is not tested

### C-08: The superlattice intensity as a probe of the degree of charge order η

**Internal evidence.** The paper states in the next sentences that the same structure factor "is also sensitive to the ionic displacement structurally coupled to the charge order" and that ΔI/I can reflect changes in both (pp. 11-12). The measurements are at 10 and 15 keV; the iron K edge is at about 7.1 keV (general knowledge, not from the sources), so there is no resonant enhancement, and the reference given for the valence-state contrast is a resonant study [16]. No structure-factor calculation separates the charge and ionic contributions at these energies. The paper's electronic-versus-ionic argument leans on timing (a step within the instrument response cannot be ionic motion) and so does not need the separation for the early step, but does need it for what the later decay means.

**Literature.** Ref. [16] was not opened (record matches).

**Alternatives.** The decay at tens of ps to ns is partly ionic (displacement accompanying order).

**Standard practice.** A calculated structure factor for the reflection as a function of charge disproportion and displacement (P-8).

**Strongest reading.** The superlattice intensity vanishes without the three-dimensional charge-ordered pattern and is an order-parameter-like signal for the combined charge and ionic pattern.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 11-12
- **Would settle it:** a structure-factor calculation for (1/3 1/3 14.5) at 10 and 15 keV with and without charge disproportion
- **Summary:** the reflection tracks the order pattern, but the paper itself states it also reflects ionic displacement

### C-09: SHG is "comparatively insensitive" to the sheet shear u_IS

**Internal evidence.** Asserted: no calculation or measurement of the SHG sensitivity to a relative displacement of the Fe2+-rich and Fe3+-rich sheets is given. The SHG trace itself (Fig. 2c; Fig. 3a for comparison) has a dip to about -0.35 at about 0.22 ps and a partial recovery of about 0.1 to about -0.25 by about 0.9 ps, at the times of the superlattice's first minimum (about 0.27 ps) and partial recovery (0.6 to 0.7 ps); relative modulations are about 30 to 40 per cent (SHG) and 50 per cent (superlattice). After 0.5 ps the SHG points are 0.2 ps apart, too sparse for a 0.72-ps period, and the scatter is about ±0.02. The SHG was taken at 3.2 mJ cm-2, at the onset of saturation (SI Fig. 6c), where small changes are less visible; it probes the near-surface region, the X-ray signal the whole film.

**Literature.** Ref. [25] shows SHG following the charge-order correlation length along c [C-001]; it does not show SHG to be insensitive to sheet displacements.

**Alternatives.** The first dip and recovery are present in both signals, so a common coordinate (an oscillation of the charge-order amplitude itself, a possibility the paper's own ref. [46] suggests for a collective charge-density mode) is not excluded.

**Standard practice.** An unsaturated, finely sampled (about 50 fs) SHG trace with error bars, and a calculation of the susceptibility's dependence on sheet registration (P-23, P-29).

**Strongest reading.** SHG and the superlattice intensity both respond within 0.3 ps and both show a dip and partial recovery in the first picosecond; whether SHG is insensitive to the sheet shear is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; Fig. 3a; SI Fig. 6c
- **Would settle it:** an unsaturated, finely sampled SHG trace with error bars, and a calculation of d11 as a function of sheet displacement
- **Summary:** the SHG-versus-ionic-shear asymmetry is asserted; the SHG trace itself shows a dip and recovery at the time of the superlattice oscillation

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06, C-09 (D-09, E-01, E-02, E-05, F-01)
- Registry changes made in this phase: none
